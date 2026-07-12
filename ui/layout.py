import streamlit as st
import random
import time
from core.state_manager import StateManager
from ui.styles import inject_custom_css
from ui.sidebar import render_sidebar
from ui.components import render_welcome_screen, render_interactive_quiz
from config.constants import LOADING_MESSAGES, AppMode

def render_layout():
    """
    Main orchestration of the UI.
    Initializes state, injects styles, and decides which main view to show.
    """
    # 1. Inject Premium CSS
    inject_custom_css()
    
    # 2. Ensure State is Initialized
    StateManager.initialize()
    
    # 3. Render Sidebar
    render_sidebar()
    
    # 4. Main View Routing
    quiz_session = st.session_state.quiz_session
    latest_ai_response = st.session_state.latest_ai_response
    messages = st.session_state.messages
    current_mode = st.session_state.learning_mode
    
    main_container = st.container()
    clicked_topic = None
    
    with main_container:
        if quiz_session is not None:
            render_interactive_quiz(quiz_session)
            
        elif latest_ai_response is not None:
            # Focus the view strictly on the active lesson for this mode
            from ui.components import render_ai_response, render_chat_response
            mode_val = current_mode.value if hasattr(current_mode, 'value') else current_mode
            
            if mode_val == AppMode.CHAT.value:
                # Conversational rendering for Ask Lumi
                with st.chat_message("user"):
                    st.write(st.session_state.selected_topic)
                with st.chat_message("assistant"):
                    render_chat_response(latest_ai_response)
            else:
                # Pedagogical rendering for Learn and Real-Life
                st.markdown(f"## {st.session_state.selected_topic}")
                render_ai_response(latest_ai_response)
            
        else:
            # Blank slate for this mode
            clicked_topic = render_welcome_screen(current_mode)
                
    # 5. Input Area & Service Orchestration
    if quiz_session is None:
        mode_val = current_mode.value if hasattr(current_mode, 'value') else current_mode
        if mode_val == AppMode.LEARN.value:
            placeholder = "Explain Binary Trees"
        elif mode_val == AppMode.REAL_LIFE.value:
            placeholder = "Give a real-life example of Operating System"
        elif mode_val == AppMode.QUIZ.value:
            placeholder = "Create a quiz on Python"
        else:
            placeholder = "Ask me anything..."
            
        topic_input = st.chat_input(placeholder, disabled=st.session_state.is_loading)
        active_topic = topic_input or clicked_topic
        
        if active_topic:
            # Update State
            StateManager.add_user_message(active_topic)
            st.session_state.selected_topic = active_topic
            st.session_state.is_loading = True
            st.rerun()
            
    if st.session_state.is_loading:
        # Fetch the securely stored topic instead of relying on local UI variables that vanish on rerun
        persisted_topic = st.session_state.selected_topic
        
        # Show friendly loading message
        msg = random.choice(LOADING_MESSAGES)
        with st.spinner(f"✨ {msg}"):
            from services.learning_service import LearningService
            service = LearningService()
            
            # Fetch context
            mode = st.session_state.learning_mode
            level = st.session_state.learning_level
            # Pass recent history as context (stringified)
            history_str = "\\n".join([f"{m.role}: {m.content}" for m in messages[-3:] if isinstance(m.content, str)])
            
            # Process via isolated business logic
            result = service.process_request(persisted_topic, level, mode, history_str)
            
            if type(result).__name__ == "QuizSession":
                result.topic = persisted_topic
                StateManager.start_quiz(result)
            else:
                st.session_state.latest_ai_response = result
                StateManager.add_ai_message(result)
        
        # Reset loading state and rerun to update UI
        st.session_state.is_loading = False
        st.rerun()
