"""
AI Insights Component for Training Ground App
Provides advanced AI-powered analytics and recommendations
"""

import streamlit as st
import pandas as pd
from datetime import datetime, date, timedelta
from services.database import get_habit_logs, get_pre_match_checks, get_all_habits
from services.ai_service import ai_coach

def show_ai_insights():
    """Display AI-powered insights and recommendations"""
    
    st.markdown("# 🤖 AI Coach Insights")
    st.markdown("### Advanced Analytics & Personalized Recommendations")
    
    # Get user data
    user_data = get_comprehensive_user_data()
    
    # AI Analysis Section
    st.markdown("## 🧠 AI Pattern Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Current Status")
        st.metric("Current Streak", f"{user_data['current_streak']} days")
        st.metric("Habits Today", f"{user_data['habits_today']}")
        st.metric("Average Mood", f"{user_data['avg_mood']:.1f}/10")
        st.metric("Average Energy", f"{user_data['avg_energy']:.1f}/10")
    
    with col2:
        st.markdown("### 🎯 Performance Trends")
        if user_data['trend_direction'] == 'up':
            st.success("📈 **Improving!** You're getting better over time!")
        elif user_data['trend_direction'] == 'down':
            st.warning("📉 **Declining** - Let's get back on track!")
        else:
            st.info("📊 **Stable** - Time to push to the next level!")
        
        st.metric("Consistency Score", f"{user_data['consistency_score']:.1f}/10")
        st.metric("Best Day", user_data['best_day'])
        st.metric("Challenge Day", user_data['challenge_day'])
    
    # AI Insights
    st.markdown("## 🔍 AI Discovered Patterns")
    
    insights = ai_coach.analyze_patterns(user_data['habit_logs'], user_data['mood_data'])
    
    for insight in insights.get('insights', []):
        st.info(f"💡 {insight}")
    
    # Personalized Recommendations
    st.markdown("## 🎯 Personalized Recommendations")
    
    # Get AI suggestions
    user_profile = {
        'mood': user_data['avg_mood'],
        'energy': user_data['avg_energy'],
        'habits_count': len(get_all_habits()),
        'time_of_day': datetime.now().hour
    }
    
    suggestions = ai_coach.get_habit_suggestions([], user_profile)
    
    if suggestions:
        st.markdown("### 🤖 Coach Dembélé's Smart Suggestions")
        
        for i, suggestion in enumerate(suggestions, 1):
            with st.expander(f"{i}. {suggestion['name']}"):
                st.markdown(f"**Description:** {suggestion['description']}")
                st.markdown(f"**Metaphor:** {suggestion['metaphor']}")
                st.markdown(f"**Why this helps:** {suggestion['reason']}")
                st.markdown(f"**Coins earned:** {suggestion['coins']} ⚽")
                
                if st.button(f"Add {suggestion['name']}", key=f"add_ai_suggestion_{i}"):
                    # Auto-add the suggested habit
                    habit_id = f"ai_suggested_{suggestion['name'].lower().replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                    habit_data = {
                        'habit_id': habit_id,
                        'name': suggestion['name'],
                        'description': suggestion['description'],
                        'emoji': suggestion['name'].split(' ')[0],  # Extract emoji
                        'metaphor': suggestion['metaphor'],
                        'coins': suggestion['coins']
                    }
                    try:
                        from services.database import add_custom_habit
                        add_custom_habit(habit_data)
                        st.success(f"✅ Added {suggestion['name']} to your habits!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Error adding habit: {str(e)}")
    
    # Smart Notifications
    st.markdown("## 🔔 Smart Notifications")
    
    smart_notification = ai_coach.get_smart_notification(user_data)
    
    if smart_notification:
        st.info(f"🔔 **Smart Reminder:** {smart_notification}")
    else:
        st.success("✅ **All Good!** No urgent notifications at this time.")
    
    # AI Coaching Session
    st.markdown("## 💬 Chat with Coach Dembélé")
    
    # Get personalized AI message
    ai_message = ai_coach.get_personalized_message(user_data)
    
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 1.5rem; border-radius: 15px; color: white; margin: 1rem 0;">
        <h4 style="margin: 0 0 1rem 0; color: white;">🤖 Coach Dembélé's Message</h4>
        <p style="margin: 0; font-size: 1.1rem; line-height: 1.6;">{ai_message}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Interactive coaching
    st.markdown("### 🎮 Interactive Coaching")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("🎯 Tactical Coaching", use_container_width=True):
            tactical_advice = ai_coach.get_tactical_coaching(user_data)
            st.info(tactical_advice)
    
    with col2:
        if st.button("📊 Match Analysis", use_container_width=True):
            match_analysis = ai_coach.get_match_analysis(user_data)
            st.success(match_analysis)
    
    with col3:
        if st.button("💪 Get Motivation", use_container_width=True):
            motivation = get_motivation(user_data)
            st.warning(motivation)
    
    with col4:
        if st.button("🔧 Get Strategy", use_container_width=True):
            strategy = get_strategy(user_data)
            st.info(strategy)
    
    # Interactive Chat with Coach Dembélé
    st.markdown("### 💬 Chat with Coach Dembélé")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        user_message = st.text_input("Ask Coach Dembélé anything about tactics, motivation, or strategy:", 
                                   placeholder="e.g., 'I'm struggling with consistency' or 'How do I improve my morning routine?'")
    
    with col2:
        if st.button("Send Message", use_container_width=True, type="primary"):
            if user_message:
                chat_response = ai_coach.get_interactive_chat_response(user_message, user_data)
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #2E8B57 0%, #228B22 100%); 
                            padding: 1rem; border-radius: 10px; color: white; margin: 1rem 0;">
                    <strong>🤖 Coach Dembélé:</strong> {chat_response}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.warning("Please enter a message first!")
    
    # Quick Chat Options
    st.markdown("#### 🚀 Quick Questions")
    
    quick_questions = [
        "I need motivation",
        "Help me with consistency", 
        "What's my best formation?",
        "How do I recover from setbacks?",
        "Give me tactical advice"
    ]
    
    cols = st.columns(len(quick_questions))
    for i, question in enumerate(quick_questions):
        with cols[i]:
            if st.button(question, use_container_width=True):
                chat_response = ai_coach.get_interactive_chat_response(question, user_data)
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #4169E1 0%, #0000CD 100%); 
                            padding: 1rem; border-radius: 10px; color: white; margin: 1rem 0;">
                    <strong>🤖 Coach Dembélé:</strong> {chat_response}
                </div>
                """, unsafe_allow_html=True)

def get_comprehensive_user_data():
    """Get comprehensive user data for AI analysis"""
    
    # Get date range (last 30 days)
    end_date = date.today()
    start_date = end_date - timedelta(days=30)
    
    # Collect habit logs
    habit_logs = []
    mood_data = []
    
    for i in range(30):
        check_date = (end_date - timedelta(days=i)).strftime('%Y-%m-%d')
        day_logs = get_habit_logs(check_date)
        habit_logs.extend(day_logs)
        
        day_moods = get_pre_match_checks(check_date)
        mood_data.extend(day_moods)
    
    # Calculate metrics
    today = date.today().strftime('%Y-%m-%d')
    today_habits = get_habit_logs(today)
    habits_today = len(today_habits)
    
    # Calculate current streak
    current_streak = 0
    for i in range(30):
        check_date = (date.today() - timedelta(days=i)).strftime('%Y-%m-%d')
        day_habits = get_habit_logs(check_date)
        if day_habits:
            current_streak += 1
        else:
            break
    
    # Calculate averages
    avg_mood = sum([m['mood'] for m in mood_data]) / len(mood_data) if mood_data else 5
    avg_energy = sum([m['energy'] for m in mood_data]) / len(mood_data) if mood_data else 5
    
    # Calculate trends
    if len(mood_data) > 7:
        recent_mood = sum([m['mood'] for m in mood_data[:7]]) / 7
        older_mood = sum([m['mood'] for m in mood_data[-7:]]) / 7
        trend_direction = 'up' if recent_mood > older_mood else 'down' if recent_mood < older_mood else 'stable'
    else:
        trend_direction = 'stable'
    
    # Calculate consistency
    if habit_logs:
        daily_counts = {}
        for log in habit_logs:
            log_date = log['date']
            daily_counts[log_date] = daily_counts.get(log_date, 0) + 1
        
        if daily_counts:
            counts = list(daily_counts.values())
            consistency_score = 10 - (max(counts) - min(counts)) if counts else 5
        else:
            consistency_score = 5
    else:
        consistency_score = 5
    
    # Find best and worst days
    if habit_logs:
        daily_counts = {}
        for log in habit_logs:
            log_date = log['date']
            daily_counts[log_date] = daily_counts.get(log_date, 0) + 1
        
        if daily_counts:
            best_day = max(daily_counts, key=daily_counts.get)
            worst_day = min(daily_counts, key=daily_counts.get)
            best_day_name = datetime.strptime(best_day, '%Y-%m-%d').strftime('%A')
            worst_day_name = datetime.strptime(worst_day, '%Y-%m-%d').strftime('%A')
        else:
            best_day_name = "N/A"
            worst_day_name = "N/A"
    else:
        best_day_name = "N/A"
        worst_day_name = "N/A"
    
    return {
        'habit_logs': habit_logs,
        'mood_data': mood_data,
        'habits_today': habits_today,
        'current_streak': current_streak,
        'avg_mood': avg_mood,
        'avg_energy': avg_energy,
        'trend_direction': trend_direction,
        'consistency_score': consistency_score,
        'best_day': best_day_name,
        'challenge_day': worst_day_name
    }

def get_goal_advice(user_data):
    """Get AI-powered goal advice"""
    
    if user_data['current_streak'] > 7:
        return "🏆 You're on fire! Consider setting a bigger goal - maybe 30 days or a new habit category!"
    elif user_data['current_streak'] > 3:
        return "💪 Great progress! Focus on consistency before adding new challenges."
    else:
        return "🎯 Start small! Pick 1-2 core habits and master them before expanding."

def get_motivation(user_data):
    """Get AI-powered motivation"""
    
    if user_data['avg_mood'] > 7:
        return "🌟 You're in championship form! This positive energy is contagious - keep it up!"
    elif user_data['avg_mood'] < 5:
        return "💪 Every champion faces tough days. Small wins today lead to big victories tomorrow!"
    else:
        return "⚽ Steady progress beats perfect performance. You're building something great!"

def get_strategy(user_data):
    """Get AI-powered strategy advice"""
    
    if user_data['consistency_score'] < 6:
        return "🎯 Focus on consistency over quantity. Better to do 2 habits daily than 5 habits sometimes."
    elif user_data['habits_today'] == 0:
        return "🚀 Start with one small habit today. Momentum builds from the first step!"
    else:
        return "📈 You're doing well! Consider adding one new habit or increasing the difficulty of existing ones."




