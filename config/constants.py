from enum import Enum

class LearningLevel(str, Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"

class AppMode(str, Enum):
    LEARN = "📘 Learn"
    REAL_LIFE = "🌍 See It in Real Life"
    QUIZ = "🧠 Challenge Me"
    CHAT = "💬 Ask Lumi"

LOADING_MESSAGES = [
    "Lumi is thinking...",
    "Reading the textbooks...",
    "Preparing your lesson...",
    "Gathering thoughts...",
]
