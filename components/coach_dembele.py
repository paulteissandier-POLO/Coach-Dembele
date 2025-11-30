import streamlit as st
import random
from services.ai_service import ai_coach
from services.database import get_habit_logs, get_recent_checks
from datetime import date, timedelta

def show_coach_dembele():
    """Display Coach Dembélé mascot with motivational messages"""
    
    st.markdown("""
    <div class="coach-card">
        <h2>👨‍🏫 Coach Dembélé</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Coach avatar (using emoji and styling)
    st.markdown("""
    <div style="text-align: center; font-size: 4rem; margin: 1rem 0;">
        ⚽👨‍🏫
    </div>
    """, unsafe_allow_html=True)
    
    # Motivational messages
    messages = [
        "⚽ 'Every champion was once a rookie who refused to give up!'",
        "🎯 'Success is the sum of small efforts repeated day in and day out.'",
        "🏆 'The difference between ordinary and extraordinary is that little extra.'",
        "⚡ 'You don't have to be great to get started, but you have to get started to be great.'",
        "🌟 'Your only limit is your mind!'",
        "🔥 'Champions train, losers complain!'",
        "💎 'Hard work beats talent when talent doesn't work hard.'",
        "🚀 'The way to get started is to quit talking and begin doing.'",
        "🥇 'Every match is a chance to prove yourself!'",
        "⚽ 'Practice makes perfect, but perfect practice makes champions!'",
        "🏟️ 'The pitch is your stage, make every moment count!'",
        "👑 'Legends are made in the daily grind!'"
    ]
    
    # Get AI-powered personalized message
    user_data = get_user_data_for_ai()
    ai_message = ai_coach.get_personalized_message(user_data)
    
    st.markdown(f"""
    <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin: 1rem 0;">
        <p style="margin: 0; font-style: italic;">{ai_message}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Coach stats
    st.markdown("### 📊 Coach's Notes")
    
    # Get today's date for context
    today = st.session_state.get('today', 'Today')
    
    st.info(f"📅 {today} - Ready to train like a champion!")
    
    # Quick tip
    tips = [
        "💧 Hydration is key to peak performance on the pitch!",
        "🧘‍♂️ Take 5 deep breaths before starting your training",
        "📝 Write down 3 things you're grateful for",
        "🏃‍♂️ A 10-minute walk can boost your energy",
        "📚 Read for 15 minutes to expand your tactical knowledge",
        "🎵 Listen to your favorite pump-up song",
        "🍎 Fuel your body with nutritious foods for match day",
        "😴 Get 7-8 hours of quality sleep for recovery",
        "⚽ Practice your skills for 15 minutes daily",
        "🏟️ Visualize your success on the pitch"
    ]
    
    # Get smart notification if applicable
    smart_notification = ai_coach.get_smart_notification(user_data)
    if smart_notification:
        st.info(f"🔔 **Smart Reminder:** {smart_notification}")
    
    tip = random.choice(tips)
    st.success(f"💡 **Today's Tip:** {tip}")

def get_user_data_for_ai():
    """Get user data for AI analysis"""
    today = date.today().strftime('%Y-%m-%d')
    
    # Get today's habits
    today_habits = get_habit_logs(today)
    habits_today = len(today_habits)
    
    # Get recent mood data
    recent_checks = get_recent_checks(1)
    mood = recent_checks[0]['mood'] if recent_checks else 5
    energy = recent_checks[0]['energy'] if recent_checks else 5
    
    # Calculate current streak
    current_streak = 0
    for i in range(30):  # Check last 30 days
        check_date = (date.today() - timedelta(days=i)).strftime('%Y-%m-%d')
        day_habits = get_habit_logs(check_date)
        if day_habits:
            current_streak += 1
        else:
            break
    
    return {
        'mood': mood,
        'energy': energy,
        'habits_today': habits_today,
        'current_streak': current_streak,
        'recent_performance': 'Good' if habits_today > 3 else 'Needs improvement'
    }
