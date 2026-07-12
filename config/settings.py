import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    DEFAULT_MODEL = "gemini-2.5-flash"
    APP_NAME = "✨ Lumi"
    APP_SUBTITLE = "Your Intelligent Learning Companion"

settings = Settings()
