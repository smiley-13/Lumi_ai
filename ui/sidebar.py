import streamlit as st
import random
from config.constants import LearningLevel, AppMode
from core.state_manager import StateManager

QUICK_TIPS = [
    "Try asking: 'What is Machine Learning?' in Learn mode.",
    "Challenge yourself! Generate a quiz on DBMS.",
    "Stuck on abstract concepts? Try 'Real-Life Examples'.",
    "Ask Lumi to explain complex code snippets.",
    "Did you know? You can download PDF notes after every lesson.",
    "Set the difficulty to Beginner if you want simpler analogies.",
    "Use 'Ask Lumi' for a pure conversational chat.",
    "Data Structures are easier when you see Real-Life Examples!",
    "Lumi adapts to your level, try switching to Advanced.",
    "A 5-question quiz a day keeps the bugs away!"
]

def render_sidebar():
    """
    Renders the professional settings sidebar for Lumi.
    Handles mode switching, difficulty level, and session management.
    """
    with st.sidebar:
        st.markdown("<h2 style='text-align: center; margin-bottom: 0;'>✨ Lumi</h2>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #a0aec0; margin-top: 0;'>Settings & Dashboard</p>", unsafe_allow_html=True)
        st.markdown("---")
        
        # 1. Learning Mode Selector
        st.markdown("### 🎯 Activity")
        current_mode = st.session_state.learning_mode
        mode_options = [e.value for e in AppMode]
        selected_mode = st.radio(
            "What would you like to do?",
            options=mode_options,
            index=mode_options.index(current_mode.value),
            label_visibility="collapsed"
        )
        
        if selected_mode != current_mode.value:
            StateManager.reset_activity_context()
            StateManager.set_learning_mode(AppMode(selected_mode))
            st.rerun()
            
        st.markdown("<br>", unsafe_allow_html=True)
            
        # 2. Learning Level Selector
        st.markdown("### 🎓 Difficulty Level")
        current_level = st.session_state.learning_level
        level_options = [e.value for e in LearningLevel]
        
        # Use segmented control if available, fallback to styled radio
        if hasattr(st, "segmented_control"):
            selected_level = st.segmented_control(
                "Select your comfort level:",
                options=level_options,
                default=current_level.value,
                label_visibility="collapsed"
            )
        else:
            selected_level = st.radio(
                "Select your comfort level:",
                options=level_options,
                index=level_options.index(current_level.value),
                horizontal=True,
                label_visibility="collapsed"
            )
            
        # If segmented_control is clicked to unselect, it returns None. Prevent that.
        if selected_level and selected_level != current_level.value:
            StateManager.set_learning_level(LearningLevel(selected_level))
            st.rerun()

        st.markdown("---")
        
        # 3. Session Statistics
        st.markdown("### 📊 Session Stats")
        
        msg_count = len([m for m in st.session_state.messages if m.role == 'user'])
        
        # We don't explicitly track total quizzes across the session in state_manager yet,
        # but we can check if there's an active one.
        is_quiz_active = 1 if st.session_state.quiz_session else 0
        
        col1, col2 = st.columns(2)
        col1.metric("Messages", msg_count)
        col2.metric("Difficulty", current_level.value[:3].upper())
        
        st.markdown(f"<p style='color: #a0aec0; font-size: 0.9rem; margin-top: 0.5rem;'><b>Topic:</b> {st.session_state.selected_topic or 'None'}</p>", unsafe_allow_html=True)
        
        st.markdown("---")
        
        # 4. Quick Tips
        tip = random.choice(QUICK_TIPS)
        st.markdown(f"""
        <div style='background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(255, 255, 255, 0.05); border-radius: 8px; padding: 1rem;'>
            <h4 style='margin: 0 0 0.5rem 0; color: #4facfe;'>💡 Tip</h4>
            <p style='margin: 0; font-size: 0.9rem; color: #e2e8f0;'>{tip}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # 5. Session Management
        if st.button("🧹 Clear Session", use_container_width=True):
            StateManager.clear_session()
            st.rerun()
            
        st.markdown("---")
        
        # 6. About Section
        st.markdown("### ℹ️ About Lumi")
        st.caption(
            "**Version 1.0**\n\n"
            "**Built with:**\n"
            "• Python\n"
            "• Streamlit\n"
            "• Google Gemini\n\n"
            "*Capstone Project*"
        )
