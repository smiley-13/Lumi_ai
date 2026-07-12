import streamlit as st
import random
import time
from datetime import datetime
from models.response import AIResponse
from models.quiz import QuizSession
from config.constants import LOADING_MESSAGES, AppMode
from services.pdf_service import PDFService

def render_welcome_screen(mode: AppMode) -> str | None:
    """Renders the initial landing experience and returns a clicked topic if any."""
    mode_val = mode.value if hasattr(mode, 'value') else mode
    
    st.markdown("<h1 style='text-align: center; font-size: 3.5rem; margin-bottom: 0;'>✨ Lumi</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #a0aec0; font-weight: 400; margin-top: 0;'>Your Intelligent Learning Companion</h3>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; font-weight: 500; margin-bottom: 0;'>Welcome back!</h2>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #a0aec0; font-weight: 400; margin-top: 0;'>What would you like to learn today?</h3>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center; font-size: 1.1rem; color: #e2e8f0; margin-top: 1rem;'>Choose one of the learning modes below or type a topic to start.</p>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # 2. Four Feature Cards
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class='glass-card' style='height: 140px; padding: 1rem;'>
            <h4 style='margin-top: 0;'>📘 Learn</h4>
            <p style='color: #a0aec0; margin-bottom: 0;'>Understand new topics step by step.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class='glass-card' style='height: 140px; padding: 1rem;'>
            <h4 style='margin-top: 0;'>🧠 Challenge Me</h4>
            <p style='color: #a0aec0; margin-bottom: 0;'>Test your understanding with quizzes.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='glass-card' style='height: 140px; padding: 1rem;'>
            <h4 style='margin-top: 0;'>🌍 Real-Life Examples</h4>
            <p style='color: #a0aec0; margin-bottom: 0;'>See concepts through everyday examples.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class='glass-card' style='height: 140px; padding: 1rem;'>
            <h4 style='margin-top: 0;'>💬 Ask Lumi</h4>
            <p style='color: #a0aec0; margin-bottom: 0;'>Ask any question and get clear explanations.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    clicked_topic = None
    
    # 3. Trending Today
    st.markdown("### 🔥 Trending Today")
    tr_col1, tr_col2, tr_col3 = st.columns(3)
    trending = ["Generative AI", "Deep Learning", "Python", "DBMS", "Cloud Computing", "Data Structures"]
    
    if tr_col1.button(trending[0], use_container_width=True, key="tr0"): clicked_topic = trending[0]
    if tr_col2.button(trending[1], use_container_width=True, key="tr1"): clicked_topic = trending[1]
    if tr_col3.button(trending[2], use_container_width=True, key="tr2"): clicked_topic = trending[2]
    if tr_col1.button(trending[3], use_container_width=True, key="tr3"): clicked_topic = trending[3]
    if tr_col2.button(trending[4], use_container_width=True, key="tr4"): clicked_topic = trending[4]
    if tr_col3.button(trending[5], use_container_width=True, key="tr5"): clicked_topic = trending[5]
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # 4. Popular Topics
    st.markdown("### 🌟 Popular Topics")
    t_col1, t_col2, t_col3 = st.columns(3)
    topics = ["Machine Learning", "Python", "Data Structures", "DBMS", "Operating Systems", "Artificial Intelligence"]
    
    if t_col1.button(topics[0], use_container_width=True, key="pop0"): clicked_topic = topics[0]
    if t_col2.button(topics[1], use_container_width=True, key="pop1"): clicked_topic = topics[1]
    if t_col3.button(topics[2], use_container_width=True, key="pop2"): clicked_topic = topics[2]
    if t_col1.button(topics[3], use_container_width=True, key="pop3"): clicked_topic = topics[3]
    if t_col2.button(topics[4], use_container_width=True, key="pop4"): clicked_topic = topics[4]
    if t_col3.button(topics[5], use_container_width=True, key="pop5"): clicked_topic = topics[5]
    
    return clicked_topic

def render_ai_response(response: AIResponse):
    """Renders the pedagogical AI response into structured visual cards."""
    
    # 1. Encouragement
    if response.encouragement:
        st.markdown(f"<div style='color: #48bb78; font-weight: 500; margin-bottom: 1rem;'>💡 {response.encouragement}</div>", unsafe_allow_html=True)
        
    # 2. Explanation
    if response.explanation:
        st.markdown("### 📖 Explanation")
        st.markdown(f"<div class='glass-card'>{response.explanation}</div>", unsafe_allow_html=True)
        
    # 3. Real-Life Example
    if response.real_life_example:
        st.markdown("### 🌍 Real-Life Example")
        st.markdown(f"<div class='glass-card'>{response.real_life_example}</div>", unsafe_allow_html=True)
        
    # 4. Key Takeaways
    if response.key_takeaways:
        st.markdown("### 📌 Key Takeaways")
        items = "".join([f"<li style='margin-bottom: 0.5rem;'>{item}</li>" for item in response.key_takeaways])
        st.markdown(f"<div class='glass-card'><ul>{items}</ul></div>", unsafe_allow_html=True)
        
    # 5. Follow-up Question (Special Callout)
    if response.follow_up_question:
        st.markdown(f"""
        <div class='callout-card'>
            <h4 style='margin-top: 0; color: #4facfe;'>💭 Think About This...</h4>
            <p style='margin-bottom: 0;'>{response.follow_up_question}</p>
        </div>
        """, unsafe_allow_html=True)
            
    # 6. Download Notes (PDF)
    st.markdown("<br>", unsafe_allow_html=True)
    pdf_bytes = PDFService.generate_lesson_pdf(
        topic=st.session_state.selected_topic,
        level=st.session_state.learning_level.value,
        explanation=response.explanation or "",
        real_life=response.real_life_example or "",
        takeaways=response.key_takeaways or []
    )
    
    st.download_button(
        label="📄 Download Notes",
        data=pdf_bytes,
        file_name=f"{st.session_state.selected_topic.replace(' ', '_')}_Lesson_Notes.pdf",
        mime="application/pdf"
    )

def render_chat_response(response: AIResponse):
    """Renders a natural conversational response for Ask Lumi mode."""
    chat_text = ""
    
    if response.encouragement:
        chat_text += f"{response.encouragement}\\n\\n"
        
    if response.explanation:
        chat_text += f"{response.explanation}\\n\\n"
        
    if response.follow_up_question:
        chat_text += f"*{response.follow_up_question}*"
        
    st.write(chat_text)

def render_interactive_quiz(quiz: QuizSession):
    """Renders an interactive quiz question without losing state."""
    st.markdown("### 🧠 Challenge Time")
    
    if quiz.completed:
        total = len(quiz.questions)
        correct = quiz.score
        percentage = int((correct / total) * 100) if total > 0 else 0
        
        if percentage >= 90:
            msg = "🌟 Excellent"
            strengths = "Mastery of core concepts."
            areas = "Ready for advanced topics."
        elif percentage >= 70:
            msg = "👏 Great Job"
            strengths = "Good fundamental understanding."
            areas = "Review minor edge cases."
        elif percentage >= 50:
            msg = "👍 Good Effort"
            strengths = "Familiar with the basics."
            areas = "Re-read the step-by-step explanations."
        else:
            msg = "📚 Keep Practicing"
            strengths = "Willingness to learn."
            areas = "Needs a complete review of the topic."
            
        st.success("🎉 Quiz completed!")
        
        st.markdown(f"""
        <div class='glass-card' style='text-align: center; margin-top: 1rem;'>
            <h2 style='margin-top: 0;'>Results for {quiz.topic}</h2>
            <h3 style='color: #4facfe; margin: 1rem 0; font-size: 3rem;'>{percentage}%</h3>
            <p style='font-size: 1.1rem; color: #e2e8f0;'>
                <strong>Correct Answers:</strong> {correct} / {total} <br>
                <strong>Time Completed:</strong> {datetime.now().strftime("%I:%M %p")}
            </p>
            <h3 style='margin-bottom: 1rem;'>{msg}</h3>
            
            <div style='display: flex; justify-content: space-around; text-align: left; background: rgba(255,255,255,0.05); padding: 1rem; border-radius: 8px;'>
                <div>
                    <strong>💪 Strengths:</strong><br>
                    <span style='color: #a0aec0;'>{strengths}</span>
                </div>
                <div>
                    <strong>🎯 Areas to Improve:</strong><br>
                    <span style='color: #a0aec0;'>{areas}</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("#### 🚀 Suggested Next Steps")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            if st.button("🔄 Retry Quiz", use_container_width=True):
                from core.state_manager import StateManager
                StateManager.reset_quiz()
                st.rerun()
        with col2:
            if st.button("📘 Learn Topic", use_container_width=True):
                from core.state_manager import StateManager
                StateManager.reset_quiz()
                StateManager.set_learning_mode(AppMode.LEARN)
                st.session_state.selected_topic = quiz.topic
                st.rerun()
        with col3:
            if st.button("🌍 Real-Life Example", use_container_width=True):
                from core.state_manager import StateManager
                StateManager.reset_quiz()
                StateManager.set_learning_mode(AppMode.REAL_LIFE)
                st.session_state.selected_topic = quiz.topic
                st.rerun()
        with col4:
            if st.button("🏠 Back to Home", use_container_width=True):
                from core.state_manager import StateManager
                StateManager.reset_activity_context()
                st.rerun()
        return

    q_idx = quiz.current_question_index
    question = quiz.questions[q_idx]
    
    st.markdown(f"**Question {q_idx + 1} of {len(quiz.questions)}**")
    
    # Render question inside a card
    st.markdown(f"<div class='glass-card'><h4>{question.question}</h4></div>", unsafe_allow_html=True)
    
    # Unique key for the form based on question index to prevent state collision
    with st.form(key=f"quiz_form_{q_idx}"):
        selected_option = st.radio("Select your answer:", question.options, index=None)
        submitted = st.form_submit_button("Submit Answer", type="primary")
        
        if submitted:
            if not selected_option:
                st.warning("Please select an answer.")
            else:
                is_correct = (selected_option == question.correct_answer)
                
                # Increment the score exactly once when the correct answer is submitted
                if is_correct:
                    quiz.score += 1
                    
                # We store evaluation state in session so it survives a rerun for "Next Question"
                st.session_state[f"eval_{q_idx}"] = {
                    "correct": is_correct,
                    "selected": selected_option
                }

    # Render Feedback if evaluated
    eval_state = st.session_state.get(f"eval_{q_idx}")
    if eval_state:
        if eval_state["correct"]:
            st.success("✅ Correct!")
        else:
            st.error(f"❌ Not quite. The correct answer was: **{question.correct_answer}**")
            
        st.markdown("**Explanation:**")
        st.info(question.explanation)
        
        if st.button("Next Question"):
            quiz.current_question_index += 1
            if quiz.current_question_index >= len(quiz.questions):
                quiz.completed = True
            st.rerun()

def render_loading_message():
    """Renders a dynamic, friendly loading message."""
    msg = random.choice(LOADING_MESSAGES)
    with st.spinner(msg):
        time.sleep(0.1) # Placeholder
