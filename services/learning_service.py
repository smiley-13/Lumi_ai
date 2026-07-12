from config.constants import LearningLevel, AppMode
from core.prompts import build_learning_prompt, build_real_life_example_prompt, build_quiz_prompt, SYSTEM_INSTRUCTION
from services.gemini_service import GeminiService
from models.response import AIResponse
from models.quiz import QuizSession

class LearningService:
    """
    Orchestrates the business logic for Lumi's learning features.
    Sits between the UI and the pure infrastructure GeminiService.
    """
    def __init__(self):
        self.gemini = GeminiService()

    def process_request(self, topic: str, level: LearningLevel, mode: AppMode, history: str = ""):
        """
        Processes a user request based on the current mode and routes it to the correct prompt builder.
        """
        # Handle mode enum or string value dynamically
        mode_val = mode.value if hasattr(mode, 'value') else mode

        if mode_val == AppMode.QUIZ.value:
            prompt = build_quiz_prompt(topic, level)
            return self.gemini.generate_structured_response(prompt, SYSTEM_INSTRUCTION, QuizSession)
        elif mode_val == AppMode.REAL_LIFE.value:
            prompt = build_real_life_example_prompt(topic, level)
            return self.gemini.generate_structured_response(prompt, SYSTEM_INSTRUCTION, AIResponse)
        elif mode_val == AppMode.CHAT.value:
            from core.prompts import build_general_chat_prompt
            prompt = build_general_chat_prompt(topic, level, history)
            return self.gemini.generate_structured_response(prompt, SYSTEM_INSTRUCTION, AIResponse)
        else:
            # LEARN mode defaults to the progressive learning explanation
            prompt = build_learning_prompt(topic, level, history)
            return self.gemini.generate_structured_response(prompt, SYSTEM_INSTRUCTION, AIResponse)
