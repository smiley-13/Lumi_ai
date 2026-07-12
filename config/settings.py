import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

def get_gemini_api_key():
    try:
        if "GEMINI_API_KEY" in st.secrets:
            return st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass
        
    return os.getenv("GEMINI_API_KEY", "")

class Settings:
    GEMINI_API_KEY = get_gemini_api_key()
    DEFAULT_MODEL = "gemini-2.5-flash"
    APP_NAME = "✨ Lumi"
    APP_SUBTITLE = "Your Intelligent Learning Companion"

settings = Settings()
