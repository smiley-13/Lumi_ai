from pydantic import BaseModel
from typing import List

class QuizQuestion(BaseModel):
    """
    Represents a single question within a quiz.
    
    Attributes:
        question (str): The question text.
        options (List[str]): A list of possible answers.
        correct_answer (str): The correct option (must exactly match one of the options).
        explanation (str): The explanation for why the correct answer is right.
    """
    question: str
    options: List[str]
    correct_answer: str
    explanation: str

class QuizSession(BaseModel):
    """
    Manages the state of an active quiz session.
    
    Attributes:
        topic (str): The subject matter of the quiz.
        questions (List[QuizQuestion]): The list of generated questions.
        current_question_index (int): The index of the question currently being presented.
        score (int): The user's current score.
        completed (bool): Whether the quiz has been finished.
    """
    topic: str
    questions: List[QuizQuestion]
    current_question_index: int = 0
    score: int = 0
    completed: bool = False
    start_time: float = 0.0
    end_time: float = 0.0
