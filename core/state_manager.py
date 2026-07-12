import streamlit as st
from typing import List, Optional, Dict, Any
from models.message import Message
from models.quiz import QuizSession
from models.response import AIResponse
from config.constants import LearningLevel, AppMode

class StateManager:
    """
    Centralized manager for Streamlit session_state.
    Ensures safe, type-hinted access to application state and prevents direct
    modification of session variables from other modules.
    """
    
    @staticmethod
    def initialize() -> None:
        """Initializes all required session state variables if they don't exist."""
        if "messages" not in st.session_state:
            st.session_state.messages = []
        if "learning_level" not in st.session_state:
            st.session_state.learning_level = LearningLevel.INTERMEDIATE
        if "learning_mode" not in st.session_state:
            st.session_state.learning_mode = AppMode.LEARN
        if "selected_topic" not in st.session_state:
            st.session_state.selected_topic = ""
        if "quiz_session" not in st.session_state:
            st.session_state.quiz_session = None
        if "is_loading" not in st.session_state:
            st.session_state.is_loading = False
        if "latest_ai_response" not in st.session_state:
            st.session_state.latest_ai_response = None
        if "feedback_state" not in st.session_state:
            st.session_state.feedback_state = {}

    @staticmethod
    def clear_session() -> None:
        """Clears all session data and resets to defaults."""
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        StateManager.initialize()

    @staticmethod
    def reset_activity_context() -> None:
        """Clears the visible lesson or quiz without wiping the entire session memory."""
        st.session_state.quiz_session = None
        st.session_state.latest_ai_response = None
        st.session_state.selected_topic = ""

    @staticmethod
    def add_user_message(content: str) -> None:
        """
        Adds a user message to the conversation history.
        
        Args:
            content (str): The text content of the user's message.
        """
        message = Message(role="user", content=content)
        st.session_state.messages.append(message)

    @staticmethod
    def add_ai_message(content: Any) -> None:
        """
        Adds an AI message to the conversation history.
        
        Args:
            content (Any): The text content or structured AIResponse object.
        """
        message = Message(role="assistant", content=content)
        st.session_state.messages.append(message)

    @staticmethod
    def set_learning_level(level: LearningLevel) -> None:
        """
        Sets the user's preferred learning difficulty.
        
        Args:
            level (LearningLevel): The new learning level.
        """
        st.session_state.learning_level = level

    @staticmethod
    def set_learning_mode(mode: AppMode) -> None:
        """
        Sets the current application mode.
        
        Args:
            mode (AppMode): The new application mode (e.g., Learn, Quiz).
        """
        st.session_state.learning_mode = mode

    @staticmethod
    def start_quiz(quiz_session: QuizSession) -> None:
        """
        Initializes an active quiz session and switches the app mode.
        
        Args:
            quiz_session (QuizSession): The newly generated quiz session model.
        """
        import time
        quiz_session.start_time = time.time()
        st.session_state.quiz_session = quiz_session
        st.session_state.learning_mode = AppMode.QUIZ

    @staticmethod
    def reset_quiz() -> None:
        """Clears the currently active quiz session."""
        st.session_state.quiz_session = None
