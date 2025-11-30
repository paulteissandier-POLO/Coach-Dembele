import streamlit as st
import pandas as pd
import altair as alt
from datetime import datetime, date, timedelta
import os

# Import database service (Supabase if available, SQLite as fallback)
try:
    from services.supabase_service import supabase_service
    from supabase_config import SUPABASE_URL, SUPABASE_KEY
    USE_SUPABASE = bool(SUPABASE_URL and SUPABASE_KEY)
    if not USE_SUPABASE:
        from services.database import get_habit_logs, get_pre_match_checks, get_morning_routines, get_all_habits
except ImportError:
    from services.database import get_habit_logs, get_pre_match_checks, get_morning_routines, get_all_habits
    USE_SUPABASE = False
from services.ai_service import ai_coach

def show_analytics():
    """Display analytics dashboard with radar charts and heatmaps"""
    
    st.markdown("# 📈 Analytics Dashboard")
    st.markdown("### Your performance metrics and insights")
    
    # Coach Dembélé's message
    st.info("👨‍🏫 **Coach Dembélé says:** 'Champions analyze their performance to improve. Let's see how you're doing!'")
    
    # Date range selector
    st.markdown("---")
    st.markdown("### 📅 Select Time Period")
    
    col1, col2 = st.columns(2)
    
    with col1:
        start_date = st.date_input("Start Date", value=date.today() - timedelta(days=30))
    
    with col2:
        end_date = st.date_input("End Date", value=date.today())
    
    # Get data for the selected period
    habit_data = []
    mood_data = []
    
    # Get all habits (default + custom)
    if USE_SUPABASE:
        all_habits = supabase_service.get_all_habits()
    else:
        all_habits = get_all_habits()
    total_habits = len(all_habits)
    
    if USE_SUPABASE:
        # Use Supabase for efficient data fetching
        habit_logs = supabase_service.get_habit_logs_range(start_date.strftime('%Y-%m-%d'), end_date.strftime('%Y-%m-%d'))
        mood_logs = supabase_service.get_pre_match_checks_range(start_date.strftime('%Y-%m-%d'), end_date.strftime('%Y-%m-%d'))
        
        # Process habit data
        daily_habits = {}
        for log in habit_logs:
            date_str = log['date']
            if date_str not in daily_habits:
                daily_habits[date_str] = 0
            daily_habits[date_str] += 1
        
        for date_str, count in daily_habits.items():
            habit_data.append({
                'date': date_str,
                'habits_completed': count,
                'total_habits': total_habits
            })
        
        # Process mood data
        for mood in mood_logs:
            mood_data.append({
                'date': mood['date'],
                'mood': mood['mood'],
                'energy': mood['energy'],
                'focus': mood['focus'],
                'calmness': mood['confidence']  # Map confidence to calmness
            })
    else:
        # Use SQLite (original method)
        current_date = start_date
        while current_date <= end_date:
            date_str = current_date.strftime('%Y-%m-%d')
            
            # Get habit logs for this date
            day_habits = get_habit_logs(date_str)
            habit_data.append({
                'date': date_str,
                'habits_completed': len(day_habits),
                'total_habits': total_habits
            })
            
            # Get mood data for this date
            day_moods = get_pre_match_checks(date_str)
            if day_moods:
                mood_data.append({
                    'date': date_str,
                    'mood': day_moods[0]['mood'],
                    'energy': day_moods[0]['energy'],
                    'focus': day_moods[0]['focus'],
                    'calmness': day_moods[0]['calmness']
                })
            
            current_date += timedelta(days=1)
    
    # Convert to DataFrames
    habit_df = pd.DataFrame(habit_data)
    mood_df = pd.DataFrame(mood_data)
    
    # Overall stats
    st.markdown("---")
    st.markdown("### 📊 Overall Performance")
    
    if not habit_df.empty:
        total_days = len(habit_df)
        total_habits = habit_df['habits_completed'].sum()
        avg_daily = habit_df['habits_completed'].mean()
        best_day = habit_df['habits_completed'].max()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📅 Days Tracked", total_days)
        
        with col2:
            st.metric("🏈 Total Habits", total_habits)
        
        with col3:
            st.metric("📊 Daily Average", f"{avg_daily:.1f}")
        
        with col4:
            st.metric("🏆 Best Day", best_day)
    
    # Habit completion trend
    st.markdown("---")
    st.markdown("### 📈 Habit Completion Trend")
    
    if not habit_df.empty:
        # Create trend chart
        chart = alt.Chart(habit_df).mark_line(point=True, strokeWidth=3).encode(
            x=alt.X('date:T', title='Date'),
            y=alt.Y('habits_completed:Q', title='Habits Completed', scale=alt.Scale(domain=[0, total_habits])),
            tooltip=['date', 'habits_completed']
        ).properties(
            width=600,
            height=300,
            title="Daily Habit Completion"
        )
        
        st.altair_chart(chart, use_container_width=True)
        
        # Add average line
        avg_line = alt.Chart(habit_df).mark_rule(color='red', strokeDash=[5, 5]).encode(
            y=alt.Y('mean(habits_completed):Q')
        )
        
        st.altair_chart(chart + avg_line, use_container_width=True)
    
    # Mental state radar chart
    st.markdown("---")
    st.markdown("### 🧠 Mental State Analysis")
    
    if not mood_df.empty:
        # Calculate averages
        avg_mood = mood_df['mood'].mean()
        avg_energy = mood_df['energy'].mean()
        avg_focus = mood_df['focus'].mean()
        avg_calmness = mood_df['calmness'].mean()
        
        # Create metrics chart data
        metrics_data = pd.DataFrame({
            'Metric': ['Mood', 'Energy', 'Focus', 'Calmness'],
            'Score': [avg_mood, avg_energy, avg_focus, avg_calmness],
            'Max': [10, 10, 10, 10]
        })
        
        # Create bar chart using Altair (replacing radar chart)
        metrics_chart = alt.Chart(metrics_data).mark_bar(size=40).encode(
            x=alt.X('Metric:O', title='Metric', sort=None),
            y=alt.Y('Score:Q', title='Score (out of 10)', scale=alt.Scale(domain=[0, 10])),
            color=alt.Color('Score:Q', 
                          scale=alt.Scale(domain=[0, 10], scheme='greenblue'),
                          legend=None),
            tooltip=['Metric', 'Score']
        ).properties(
            width=600,
            height=300,
            title="Your Mental State Metrics"
        )
        
        st.altair_chart(metrics_chart, use_container_width=True)
        
        # Show individual metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("😊 Mood", f"{avg_mood:.1f}/10")
        
        with col2:
            st.metric("⚡ Energy", f"{avg_energy:.1f}/10")
        
        with col3:
            st.metric("🎯 Focus", f"{avg_focus:.1f}/10")
        
        with col4:
            st.metric("🧘‍♂️ Calmness", f"{avg_calmness:.1f}/10")
    
    # Weekly heatmap
    st.markdown("---")
    st.markdown("### 🔥 Weekly Activity Heatmap")
    
    if not habit_df.empty:
        # Create weekly heatmap
        habit_df['date'] = pd.to_datetime(habit_df['date'])
        habit_df['weekday'] = habit_df['date'].dt.day_name()
        habit_df['week'] = habit_df['date'].dt.isocalendar().week
        
        # Create heatmap
        heatmap = alt.Chart(habit_df).mark_rect().encode(
            x=alt.X('weekday:O', title='Day of Week', sort=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']),
            y=alt.Y('week:O', title='Week'),
            color=alt.Color('habits_completed:Q', 
                          scale=alt.Scale(domain=[0, 8], scheme='greenblue'),
                          title='Habits Completed'),
            tooltip=['date', 'habits_completed']
        ).properties(
            width=600,
            height=300,
            title="Weekly Habit Completion Heatmap"
        )
        
        st.altair_chart(heatmap, use_container_width=True)
    
    # Correlation analysis
    st.markdown("---")
    st.markdown("### 🔗 Habit-Mood Correlation")
    
    if not habit_df.empty and not mood_df.empty:
        # Merge data
        merged_df = pd.merge(habit_df, mood_df, on='date', how='inner')
        
        if not merged_df.empty:
            # Calculate correlations
            mood_corr = merged_df['habits_completed'].corr(merged_df['mood'])
            energy_corr = merged_df['habits_completed'].corr(merged_df['energy'])
            focus_corr = merged_df['habits_completed'].corr(merged_df['focus'])
            calmness_corr = merged_df['habits_completed'].corr(merged_df['calmness'])
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("😊 Mood Correlation", f"{mood_corr:.2f}")
            
            with col2:
                st.metric("⚡ Energy Correlation", f"{energy_corr:.2f}")
            
            with col3:
                st.metric("🎯 Focus Correlation", f"{focus_corr:.2f}")
            
            with col4:
                st.metric("🧘‍♂️ Calmness Correlation", f"{calmness_corr:.2f}")
            
            # Interpretation
            st.info("💡 **Correlation Guide:** Values closer to 1.0 mean stronger positive relationship between habits and mental state!")
    
    # AI-powered insights and recommendations
    st.markdown("---")
    st.markdown("### 🤖 AI Coach Dembélé's Insights")
    
    if not habit_df.empty:
        # Get AI-powered pattern analysis
        habit_logs = []
        mood_data = []
        
        for _, row in habit_df.iterrows():
            date_str = row['date']
            day_logs = get_habit_logs(date_str)
            habit_logs.extend(day_logs)
            
            day_moods = get_pre_match_checks(date_str)
            if day_moods:
                mood_data.extend(day_moods)
        
        # Get AI insights
        ai_analysis = ai_coach.analyze_patterns(habit_logs, mood_data)
        
        # Show AI insights
        for insight in ai_analysis.get('insights', []):
            st.markdown(insight)
        
        # Traditional insights as backup
        consistency = habit_df['habits_completed'].std()  # Lower std = more consistent
        improvement = habit_df['habits_completed'].iloc[-7:].mean() - habit_df['habits_completed'].iloc[:7].mean() if len(habit_df) >= 14 else 0
        
        if consistency < 1.5:
            st.markdown("🏆 **Excellent Consistency!** You're maintaining steady habits like a true champion!")
        elif consistency < 2.5:
            st.markdown("💪 **Good Consistency!** You're building reliable habits with room for improvement.")
        else:
            st.markdown("⚡ **Variable Performance!** Focus on building more consistent daily routines.")
        
        if improvement > 0.5:
            st.markdown("📈 **Improving Trend!** You're getting better over time - keep it up!")
        elif improvement < -0.5:
            st.markdown("📉 **Declining Trend!** Let's refocus and get back on track!")
        else:
            st.markdown("📊 **Stable Performance!** You're maintaining your current level - time to push higher!")
        
        # AI-powered recommendations
        st.markdown("#### 🎯 AI Recommendations")
        
        # Get current user profile for AI suggestions
        user_profile = {
            'mood': mood_df['mood'].mean() if not mood_df.empty else 5,
            'energy': mood_df['energy'].mean() if not mood_df.empty else 5,
            'habits_count': len(get_all_habits()),
            'time_of_day': datetime.now().hour
        }
        
        suggestions = ai_coach.get_habit_suggestions([], user_profile)
        
        if suggestions:
            st.markdown("**Coach Dembélé suggests these habits to improve your performance:**")
            for suggestion in suggestions:
                st.markdown(f"• **{suggestion['name']}** - {suggestion['reason']}")
        
        # Traditional recommendations as backup
        if avg_daily < 3:
            st.warning("• Start with 2-3 core habits and build consistency before adding more")
        elif avg_daily < 6:
            st.info("• You're doing well! Consider adding 1-2 more habits to your routine")
        else:
            st.success("• Excellent work! Focus on maintaining quality over quantity")
        
        if not mood_df.empty and avg_mood < 6:
            st.warning("• Your mood could use a boost - try the morning routine and gratitude practice")
        
        if not mood_df.empty and avg_energy < 6:
            st.warning("• Low energy detected - prioritize sleep, hydration, and light exercise")
