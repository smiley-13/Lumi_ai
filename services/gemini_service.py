import google.generativeai as genai
from google.generativeai.types import GenerationConfig
import json
from pydantic import BaseModel, ValidationError
from typing import Optional, Type, TypeVar, Any, Dict
from config.settings import settings
import logging

logger = logging.getLogger(__name__)

T = TypeVar('T', bound=BaseModel)

class GeminiService:
    """
    Core AI Engine responsible strictly for communicating with the Gemini API.
    Handles configuration, JSON schema parsing, error handling, and graceful degradation.
    Does NOT contain business logic or large prompt strings.
    """
    
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model_name = settings.DEFAULT_MODEL
        self._is_configured = False
        
        if self.api_key and self.api_key != "your_api_key_here":
            try:
                genai.configure(api_key=self.api_key)
                self._is_configured = True
            except Exception as e:
                logger.error(f"Failed to configure Gemini API: {e}")

    def _get_fallback_response(self, model_class: Type[T], error_msg: str) -> T:
        """
        Generates a graceful fallback object using the requested Pydantic model
        so the UI doesn't crash when the API fails.
        """
        # Attempt to create a dummy object. This assumes the model has fields like 
        # 'encouragement', 'explanation', or 'question' that can accept strings.
        fallback_data = {}
        schema = model_class.model_fields
        
        if "encouragement" in schema:
            fallback_data["encouragement"] = "Oops, I ran into a little trouble!"
        if "explanation" in schema:
            fallback_data["explanation"] = f"Lumi's brain is currently taking a break. (Error: {error_msg})"
        if "follow_up_question" in schema:
            fallback_data["follow_up_question"] = "Could you try asking again in a moment?"
        if "question" in schema:
            # Fallback for QuizQuestion
            fallback_data = {
                "question": "Lumi is resting. Please try again later.",
                "options": ["A", "B", "C", "D"],
                "correct_answer": "A",
                "explanation": "API Error."
            }
        
        try:
            return model_class(**fallback_data)
        except ValidationError:
            # If we absolutely cannot construct the Pydantic model, we must raise
            raise RuntimeError(f"Critical fallback failure for {model_class.__name__}: {error_msg}")

    def generate_structured_response(self, prompt: str, system_instruction: str, response_model: Type[T]) -> T:
        """
        Calls Gemini and forces a structured JSON output matching the Pydantic model.
        
        Args:
            prompt (str): The specific request built from core.prompts.
            system_instruction (str): The teacher persona instruction.
            response_model (Type[T]): The Pydantic model class to validate and return.
            
        Returns:
            T: An instance of the requested Pydantic model.
        """
        if not self._is_configured:
            return self._get_fallback_response(response_model, "API Key is missing or invalid.")

        try:
            # Initialize model with system instruction
            model = genai.GenerativeModel(
                model_name=self.model_name,
                system_instruction=system_instruction
            )
            
            # Request JSON output
            # In Gemini 1.5 Pro, we can specify response_mime_type
            generation_config = GenerationConfig(
                temperature=0.7, # Slightly creative but focused
                response_mime_type="application/json",
            )
            
            response = model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            if not response.text:
                return self._get_fallback_response(response_model, "Received an empty response from the AI.")
                
            # Strip potential markdown code fences from the response
            raw_text = response.text.strip()
            if raw_text.startswith("```json"):
                raw_text = raw_text[7:]
            if raw_text.startswith("```"):
                raw_text = raw_text[3:]
            if raw_text.endswith("```"):
                raw_text = raw_text[:-3]
            raw_text = raw_text.strip()
                
            # Parse and validate with Pydantic
            raw_dict = json.loads(raw_text)
            validated_object = response_model(**raw_dict)
            return validated_object
            
        except json.JSONDecodeError:
            logger.error(f"Malformed JSON received from Gemini: {response.text}")
            return self._get_fallback_response(response_model, "Received malformed data from the AI.")
        except ValidationError as ve:
            logger.error(f"Pydantic Validation Error: {ve}\\nRaw response: {response.text}")
            return self._get_fallback_response(response_model, "The AI's response didn't match the expected format.")
        except Exception as e:
            logger.error(f"Network or API Error: {e}")
            return self._get_fallback_response(response_model, "Network failure or API rate limit reached.")

    # Note: A streaming method for plain text would go here, but since the requirement 
    # emphasizes structured JSON, we return the parsed object synchronously. 
    # Streaming JSON is complex and often unnecessary for small pedagogical responses.
