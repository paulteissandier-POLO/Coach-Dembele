import streamlit as st

def create_navbar():
    """Create the main navigation bar"""
    
    # Initialize session state for page navigation
    if 'page' not in st.session_state:
        st.session_state.page = "🏠 Home"
    
    # Navigation options
    pages = [
        "🏠 Home",
        "🌅 Pre-Match Warm-up", 
        "⚡ Pre-Match Check",
        "💭 Mood Analyzer",
        "📊 Training Ground",
        "📈 Analytics",
        "🤖 AI Insights",
        "🏆 Rewards"
    ]
    
    # Create navigation buttons
    cols = st.columns(len(pages))
    
    for i, page in enumerate(pages):
        with cols[i]:
            if st.button(page, key=f"nav_{page}", use_container_width=True):
                st.session_state.page = page
                st.rerun()
    
    return st.session_state.page
