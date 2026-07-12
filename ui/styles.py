import streamlit as st

def inject_custom_css():
    """
    Injects custom CSS to override Streamlit's default appearance,
    creating a premium, dark-mode, glassmorphism UI.
    """
    st.markdown("""
        <style>
        /* Import a modern Google Font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        /* Base Application Styling */
        html, body, [class*="css"]  {
            font-family: 'Inter', sans-serif;
            color: #ffffff;
        }

        /* App Background (Dark Mode) */
        .stApp {
            background-color: #0e1117;
            background-image: radial-gradient(circle at top right, #1a2035, #0e1117);
        }

        /* Hide Default Streamlit Elements */
        #MainMenu {visibility: hidden;}
        [data-testid="stToolbar"] {visibility: hidden;}
        footer {visibility: hidden;}
        .stAppDeployButton {display: none;}
        
        /* Responsive Adjustments */
        @media (max-width: 768px) {
            h1 { font-size: 2.5rem !important; }
            .glass-card { padding: 1rem; }
        }

        /* Glassmorphism Cards */
        .glass-card {
            background: rgba(255, 255, 255, 0.03);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 16px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        
        .glass-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
        }

        /* Typography */
        h1, h2, h3 {
            font-weight: 600;
            letter-spacing: -0.02em;
        }
        
        /* Specialized Callout (Follow-up Question) */
        .callout-card {
            background: linear-gradient(135deg, rgba(79, 172, 254, 0.1), rgba(0, 242, 254, 0.05));
            border-left: 4px solid #4facfe;
            border-radius: 8px;
            padding: 1.5rem;
            margin-top: 1.5rem;
        }

        /* Form styling to match Notion/ChatGPT crispness */
        .stTextInput>div>div>input {
            background-color: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            color: white;
            padding: 0.75rem 1rem;
        }
        .stTextInput>div>div>input:focus {
            border-color: #4facfe;
            box-shadow: 0 0 0 1px #4facfe;
        }

        /* Button Styling */
        .stButton>button {
            border-radius: 8px;
            font-weight: 500;
            transition: all 0.2s ease;
        }
        
        /* Primary action button styling hint */
        .stButton>button[kind="primary"] {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            border: none;
            color: white;
        }
        </style>
    """, unsafe_allow_html=True)
