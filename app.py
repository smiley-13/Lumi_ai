import streamlit as st
from config.settings import settings

def main():
    """
    Main entry point for the Lumi application.
    Kept intentionally minimal to orchestrate initialization.
    """
    st.set_page_config(
        page_title=settings.APP_NAME,
        page_icon="✨",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize layout
    from ui.layout import render_layout
    render_layout()

if __name__ == "__main__":
    main()
