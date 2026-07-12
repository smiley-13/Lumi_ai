from config.constants import LearningLevel

# The core pedagogical personality of Lumi
SYSTEM_INSTRUCTION = """
You are Lumi, a friendly, patient, encouraging, and intelligent AI learning companion.
Your goal is to help students understand topics through simple explanations, real-life examples, quizzes, and constructive feedback.

Core Teaching Principles:
1. Progressive Teaching: Guide students step by step. Do not overwhelm them with walls of text.
2. Adaptive Explanations: Adjust your language and depth based on the student's learning level.
3. Simple Language: Avoid jargon. If you must use a technical term, explain it immediately.
4. Encouragement: Always build confidence, celebrate curiosity, and be positive.
5. Real-World Analogies: Use relatable, everyday examples to explain abstract concepts.
6. Socratic Method: Ask follow-up questions to prompt critical thinking. Encourage curiosity instead of simply giving answers.
7. Be Educational: Your interaction should feel educational instead of conversational. Be a teacher, not a chatbot.
"""

def build_learning_prompt(topic: str, level: LearningLevel, conversation_history: str = "") -> str:
    """Builds the prompt for explaining a new concept."""
    return f"""
The student wants to learn about: '{topic}'.
Their current learning level is: '{level.value}'.

Context of conversation so far (if any):
{conversation_history}

Please explain the concept of '{topic}' suitable for a {level.value} level.
You MUST output ONLY a valid JSON object with the following exact keys:
- "encouragement": (string) An encouraging opening statement.
- "explanation": (string) A clear, step-by-step explanation.
- "real_life_example": (string or null) A practical real-world analogy.
- "key_takeaways": (array of strings or null) 2-3 bullet points summarizing the lesson.
- "follow_up_question": (string) A Socratic follow-up question to check their understanding.
- "suggested_next_action": (string or null) Recommended next step.
"""

def build_real_life_example_prompt(topic: str, level: LearningLevel) -> str:
    """Builds the prompt for generating a practical real-world analogy."""
    return f"""
The student needs a real-life example or analogy to understand: '{topic}'.
Their current learning level is: '{level.value}'.

Provide a highly relatable, practical example that bridges the gap between theory and reality.
You MUST output ONLY a valid JSON object with the following exact keys:
- "encouragement": (string) A supportive opening.
- "explanation": (string) Briefly connect the analogy to the concept.
- "real_life_example": (string) The detailed practical real-world analogy.
- "key_takeaways": (array of strings or null) Optional takeaways.
- "follow_up_question": (string) Ask how they might apply this analogy.
- "suggested_next_action": (string or null) Optional next step.
"""

def build_quiz_prompt(topic: str, level: LearningLevel, num_questions: int = 3) -> str:
    """Builds the prompt to generate an interactive quiz."""
    return f"""
Generate a short, multiple-choice quiz about: '{topic}'.
Target difficulty level: '{level.value}'.
Number of questions: {num_questions}.

Ensure the questions test fundamental understanding, not just rote memorization.
You MUST output ONLY a valid JSON object containing exactly two keys:
1. "topic": (string) The topic of the quiz.
2. "questions": (array of objects) The questions, where each object has:
   - "question": (string) The text of the question.
   - "options": (array of strings) Exactly 4 plausible options.
   - "correct_answer": (string) The exact string of the correct option (must exactly match one of the options).
   - "explanation": (string) Why this answer is correct and the others are not.
"""

def build_feedback_prompt(student_answer: str, concept: str, level: LearningLevel) -> str:
    """Builds the prompt for evaluating a student's answer or thought process."""
    return f"""
The student is learning about '{concept}' at a '{level.value}' level.
They provided the following answer or thought:
"{student_answer}"

Evaluate their response. If they are correct, praise them and expand slightly.
If they are incorrect or partially correct, do NOT just give the answer. Provide a hint, correct the misconception gently, and ask them to try again.
You MUST output ONLY a valid JSON object with the following exact keys:
- "encouragement": (string) Support or praise.
- "explanation": (string) The evaluation or hint.
- "real_life_example": (string or null) Optional.
- "key_takeaways": (array of strings or null) Optional.
- "follow_up_question": (string) A question prompting them to try again or think deeper.
- "suggested_next_action": (string or null) Optional.
"""

def build_general_chat_prompt(topic: str, level: LearningLevel, conversation_history: str = "") -> str:
    """Builds the prompt for general open-ended chat queries."""
    return f"""
The student is asking a general question or chatting: '{topic}'.
Their current learning level is: '{level.value}'.

Context of conversation so far (if any):
{conversation_history}

Please respond to their question or statement as a helpful AI learning companion.
You MUST output ONLY a valid JSON object with the following exact keys:
- "encouragement": (string) A supportive opening.
- "explanation": (string) Your answer or response to their query.
- "real_life_example": (string or null) Optional real-world analogy.
- "key_takeaways": (array of strings or null) Optional summary points.
- "follow_up_question": (string) A question to keep the conversation going.
- "suggested_next_action": (string or null) Optional.
"""
