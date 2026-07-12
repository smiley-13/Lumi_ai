from pydantic import BaseModel
from typing import Optional, List

class AIResponse(BaseModel):
    """
    Represents the structured pedagogical response from the AI.
    
    Attributes:
        encouragement (str): A supportive, encouraging opening statement.
        explanation (str): The core educational content or concept breakdown.
        real_life_example (Optional[str]): A relatable analogy or example.
        key_takeaways (Optional[List[str]]): Bullet points summarizing the lesson.
        follow_up_question (str): A Socratic question to prompt further thinking.
        suggested_next_action (Optional[str]): Recommended next steps, like taking a quiz.
    """
    encouragement: str
    explanation: str
    real_life_example: Optional[str] = None
    key_takeaways: Optional[List[str]] = None
    follow_up_question: str
    suggested_next_action: Optional[str] = None
