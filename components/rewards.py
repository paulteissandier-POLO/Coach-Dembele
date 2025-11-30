import streamlit as st
import random
from datetime import datetime, date, timedelta
from services.database import get_habit_logs, get_morning_routines, get_pre_match_checks, get_user_coins, add_user_coins, get_user_badges, add_user_badge

def show_rewards():
    """Display the rewards system with badges and coins"""
    
    st.markdown("# 🏆 Rewards & Achievements")
    st.markdown("### Celebrate your victories and track your progress!")
    
    # Coach Dembélé's message
    st.info("👨‍🏫 **Coach Dembélé says:** 'Champions celebrate their wins! Every habit you complete earns you coins, and every milestone unlocks new badges! Every match is a chance to prove yourself!'")
    
    # Get current stats
    current_coins = get_user_coins()
    user_badges = get_user_badges()
    
    # Display current coins
    st.markdown("---")
    st.markdown("### 💰 Your Coin Balance")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <div style="text-align: center; background: linear-gradient(90deg, #FFD700 0%, #FFA500 100%); 
                    padding: 2rem; border-radius: 15px; color: white; font-size: 2rem;">
            💰 {current_coins} Coins
        </div>
        """, unsafe_allow_html=True)
    
    # Coin earning explanation
    st.markdown("#### 🎯 How to Earn Coins")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **Daily Habits:**
        • Complete any habit: +5 coins
        • Complete all habits: +20 bonus coins
        """)
    
    with col2:
        st.markdown("""
        **Special Activities:**
        • Pre-match warm-up: +10 coins
        • Pre-match check: +5 coins
        • 7-day streak: +50 coins
        """)
    
    with col3:
        st.markdown("""
        **Milestones:**
        • 30-day streak: +100 coins
        • Perfect week: +75 coins
        • New badge: +25 coins
        """)
    
    # Badges section
    st.markdown("---")
    st.markdown("### 🏅 Your Badges")
    
    # Define all possible badges
    all_badges = {
        'rookie': {
            'name': '⚽ Rookie Player',
            'description': 'Complete your first habit',
            'requirement': 'Complete 1 habit',
            'icon': '⚽'
        },
        'consistent': {
            'name': '🔥 Consistent Performer',
            'description': 'Complete habits for 7 days straight',
            'requirement': '7-day streak',
            'icon': '🔥'
        },
        'champion': {
            'name': '🏆 League Champion',
            'description': 'Complete habits for 30 days straight',
            'requirement': '30-day streak',
            'icon': '🏆'
        },
        'morning_master': {
            'name': '🌅 Early Bird',
            'description': 'Complete pre-match warm-up 10 times',
            'requirement': '10 pre-match warm-ups',
            'icon': '🌅'
        },
        'mental_warrior': {
            'name': '🧠 Mental Strength',
            'description': 'Complete 20 pre-match checks',
            'requirement': '20 pre-match checks',
            'icon': '🧠'
        },
        'perfect_week': {
            'name': '⭐ Perfect Week',
            'description': 'Complete all habits every day for a week',
            'requirement': 'Perfect week',
            'icon': '⭐'
        },
        'golden_boot': {
            'name': '🥇 Golden Boot',
            'description': 'Complete pre-match warm-up before 8 AM',
            'requirement': 'Early pre-match warm-up',
            'icon': '🥇'
        },
        'streak_master': {
            'name': '⚡ Streak Master',
            'description': 'Maintain a 50-day streak',
            'requirement': '50-day streak',
            'icon': '⚡'
        },
        'clean_sheet': {
            'name': '🧤 Clean Sheet',
            'description': 'Complete all wellness habits in one day',
            'requirement': 'All wellness habits',
            'icon': '🧤'
        },
        'legend': {
            'name': '👑 Club Legend',
            'description': 'Complete 100 days of habits',
            'requirement': '100 days total',
            'icon': '👑'
        }
    }
    
    # Check which badges user has earned
    earned_badges = []
    available_badges = []
    
    for badge_id, badge_info in all_badges.items():
        if badge_id in user_badges:
            earned_badges.append((badge_id, badge_info))
        else:
            available_badges.append((badge_id, badge_info))
    
    # Display earned badges
    if earned_badges:
        st.markdown("#### 🎉 Earned Badges")
        
        cols = st.columns(3)
        for i, (badge_id, badge_info) in enumerate(earned_badges):
            with cols[i % 3]:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                            padding: 1rem; border-radius: 10px; color: white; text-align: center; margin: 0.5rem 0;">
                    <div style="font-size: 2rem;">{badge_info['icon']}</div>
                    <h4>{badge_info['name']}</h4>
                    <p style="margin: 0; font-size: 0.9rem;">{badge_info['description']}</p>
                </div>
                """, unsafe_allow_html=True)
    
    # Display available badges
    if available_badges:
        st.markdown("#### 🎯 Available Badges")
        
        cols = st.columns(3)
        for i, (badge_id, badge_info) in enumerate(available_badges):
            with cols[i % 3]:
                st.markdown(f"""
                <div style="background: rgba(0,0,0,0.1); padding: 1rem; border-radius: 10px; 
                            text-align: center; margin: 0.5rem 0; border: 2px dashed #ccc;">
                    <div style="font-size: 2rem; opacity: 0.5;">{badge_info['icon']}</div>
                    <h4 style="opacity: 0.7;">{badge_info['name']}</h4>
                    <p style="margin: 0; font-size: 0.9rem; opacity: 0.7;">{badge_info['requirement']}</p>
                </div>
                """, unsafe_allow_html=True)
    
    # Progress tracking
    st.markdown("---")
    st.markdown("### 📊 Progress Tracking")
    
    # Calculate progress towards next badges
    today = date.today()
    
    # Get recent data for progress calculation
    recent_habits = []
    recent_morning_routines = []
    recent_checks = []
    
    for i in range(30):  # Last 30 days
        check_date = today - timedelta(days=i)
        date_str = check_date.strftime('%Y-%m-%d')
        
        day_habits = get_habit_logs(date_str)
        if day_habits:
            recent_habits.append(date_str)
        
        day_routines = get_morning_routines(date_str)
        if day_routines:
            recent_morning_routines.append(date_str)
        
        day_checks = get_pre_match_checks(date_str)
        if day_checks:
            recent_checks.append(date_str)
    
    # Calculate streaks
    current_streak = 0
    for i in range(len(recent_habits)):
        if (today - timedelta(days=i)).strftime('%Y-%m-%d') in recent_habits:
            current_streak += 1
        else:
            break
    
    # Progress bars
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🔥 Current Streak")
        st.progress(min(current_streak / 7, 1.0))
        st.caption(f"{current_streak} days (Next milestone: 7 days)")
        
        st.markdown("#### 🌅 Pre-Match Warm-ups")
        st.progress(min(len(recent_morning_routines) / 10, 1.0))
        st.caption(f"{len(recent_morning_routines)} completed (Next milestone: 10)")
    
    with col2:
        st.markdown("#### 🧠 Pre-Match Checks")
        st.progress(min(len(recent_checks) / 20, 1.0))
        st.caption(f"{len(recent_checks)} completed (Next milestone: 20)")
        
        st.markdown("#### 📅 Total Days Active")
        st.progress(min(len(recent_habits) / 100, 1.0))
        st.caption(f"{len(recent_habits)} days (Next milestone: 100)")
    
    # Daily challenge
    st.markdown("---")
    st.markdown("### 🎯 Daily Challenge")
    
    # Generate a random daily challenge
    challenges = [
        "Complete all your habits today for 20 bonus coins!",
        "Do your pre-match warm-up before 8 AM for the Early Bird badge!",
        "Complete 3 wellness habits (training, meditation, gratitude) today!",
        "Write down 5 things you're grateful for instead of 3!",
        "Take a 10-minute walk and log it as training!",
        "Complete your pre-match check with all scores above 7!",
        "Try a new type of exercise today!",
        "Meditate for 15 minutes instead of 10!",
        "Practice your favorite sport for 30 minutes!",
        "Study tactics for 20 minutes today!"
    ]
    
    challenge = random.choice(challenges)
    
    st.markdown(f"""
    <div style="background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%); 
                padding: 1.5rem; border-radius: 15px; color: white; text-align: center;">
        <h3>🎯 Today's Challenge</h3>
        <p style="font-size: 1.2rem; margin: 0;">{challenge}</p>
        <p style="margin: 0.5rem 0 0 0; opacity: 0.8;">Complete for bonus coins and progress!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Leaderboard (mock data for now)
    st.markdown("---")
    st.markdown("### 🏆 Hall of Fame")
    
    st.markdown("""
    <div style="background: rgba(255,215,0,0.1); padding: 1rem; border-radius: 10px; border: 2px solid #FFD700;">
        <h4>🥇 Your Best Achievements</h4>
        <ul>
            <li>🔥 Longest streak: {current_streak} days</li>
            <li>💰 Total coins earned: {current_coins}</li>
            <li>🏅 Badges earned: {len(earned_badges)}</li>
            <li>📅 Days active: {len(recent_habits)}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Coach's final message
    st.markdown("---")
    st.markdown("### 👨‍🏫 Coach Dembélé's Final Words")
    
    if len(earned_badges) >= 5:
        st.success("🏆 **Outstanding!** You're a true champion! Keep pushing the boundaries!")
    elif len(earned_badges) >= 3:
        st.info("💪 **Great Progress!** You're building excellent habits! A few more badges and you'll be unstoppable!")
    elif len(earned_badges) >= 1:
        st.warning("⚡ **Good Start!** You're on the right track! Keep building momentum!")
    else:
        st.error("🚀 **Time to Begin!** Every champion started somewhere. Complete your first habit to earn your first badge!")
    
    # Motivational quote
    quotes = [
        "💪 'The only impossible journey is the one you never begin.'",
        "🏆 'Success is not final, failure is not fatal: it is the courage to continue that counts.'",
        "⚡ 'Don't watch the clock; do what it does. Keep going.'",
        "🌟 'The way to get started is to quit talking and begin doing.'",
        "🔥 'Champions keep playing until they get it right.'"
    ]
    
    quote = random.choice(quotes)
    st.markdown(f"""
    <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; text-align: center;">
        <p style="font-style: italic; margin: 0; font-size: 1.1rem;">{quote}</p>
    </div>
    """, unsafe_allow_html=True)
