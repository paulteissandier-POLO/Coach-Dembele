import streamlit as st
import pandas as pd
from datetime import datetime, date
import sqlite3
import os
from components.navbar import create_navbar
from components.coach_dembele import show_coach_dembele
from components.morning_routine import show_morning_routine
from components.pre_match_check import show_pre_match_check
from components.mood_analyzer import show_mood_analyzer
from components.habit_tracker import show_habit_tracker
from components.analytics import show_analytics
from components.ai_insights import show_ai_insights
from components.rewards import show_rewards
from services.database import init_database

# Page configuration
st.set_page_config(
    page_title="Training Ground",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .coach-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 1rem 0;
    }
    
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 4px solid #1e3c72;
    }
    
    .stButton > button {
        border-radius: 20px;
        border: none;
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        color: white;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Initialize database
    init_database()
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>⚽ Training Ground</h1>
        <p>Your Personal Training Companion for Building Winning Habits</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    page = create_navbar()
    
    # Show Coach Dembélé in sidebar
    with st.sidebar:
        show_coach_dembele()
    
    # Main content based on selected page
    if page == "🏠 Home":
        show_home_page()
    elif page == "🌅 Pre-Match Warm-up":
        show_morning_routine()
    elif page == "⚡ Pre-Match Check":
        show_pre_match_check()
    elif page == "💭 Mood Analyzer":
        show_mood_analyzer()
    elif page == "📊 Training Ground":
        show_habit_tracker()
    elif page == "📈 Analytics":
        show_analytics()
    elif page == "🤖 AI Insights":
        show_ai_insights()
    elif page == "🏆 Rewards":
        show_rewards()

def show_home_page():
    st.markdown("## Welcome to Your Training Ground! ⚽")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>🎯 Today's Focus</h3>
            <p>Start your morning routine and set the tone for a winning day!</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>📊 Your Stats</h3>
            <p>Track your progress and see how you're improving over time.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>🏆 Achievements</h3>
            <p>Earn badges and coins as you build consistency in your habits.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick actions
    st.markdown("### Quick Actions")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🌅 Start Pre-Match Warm-up", use_container_width=True):
            st.session_state.page = "🌅 Pre-Match Warm-up"
            st.rerun()
    
    with col2:
        if st.button("⚡ Pre-Match Check", use_container_width=True):
            st.session_state.page = "⚡ Pre-Match Check"
            st.rerun()
    
    with col3:
        if st.button("📊 View Analytics", use_container_width=True):
            st.session_state.page = "📈 Analytics"
            st.rerun()

if __name__ == "__main__":
    main()
