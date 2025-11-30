import streamlit as st
import altair as alt
from datetime import datetime, timedelta
import os

# Import database service (Supabase if available, SQLite as fallback)
try:
    from services.supabase_service import supabase_service
    from supabase_config import SUPABASE_URL, SUPABASE_KEY
    USE_SUPABASE = bool(SUPABASE_URL and SUPABASE_KEY and supabase_service.client)
    if not USE_SUPABASE:
        from services.database import save_pre_match_check, get_recent_checks
except (ImportError, ValueError):
    from services.database import save_pre_match_check, get_recent_checks
    USE_SUPABASE = False

def show_pre_match_check():
    """Display the pre-match check for mood, energy, focus, and calmness"""
    
    st.markdown("# ⚡ Pre-Match Check")
    st.markdown("### How are you feeling today? Let's assess your mental state!")
    
    # Debug info
    st.info(f"🔧 Debug: USE_SUPABASE = {USE_SUPABASE}")
    if USE_SUPABASE:
        st.info("🌐 Using Supabase database")
    else:
        st.info("💾 Using SQLite database")
    
    # Coach Dembélé's message
    st.info("👨‍🏫 **Coach Dembélé says:** 'Champions know their mental state before they compete. Rate yourself honestly - this helps us track your progress!'")
    
    # Check if already completed today
    today = datetime.now().strftime('%Y-%m-%d')
    if USE_SUPABASE:
        today_check = supabase_service.get_pre_match_checks(today)
    else:
        today_check = get_recent_checks(1)
    
    if today_check and len(today_check) > 0:
        st.success("✅ You've already completed today's pre-match check!")
        st.markdown(f"**Completed at:** {today_check[0].get('created_at', 'Today')}")
        
        if st.button("🔄 Update Check"):
            st.session_state.check_completed = False
            st.rerun()
    else:
        st.session_state.check_completed = False
    
    if not st.session_state.get('check_completed', False):
        # Rating scales
        st.markdown("---")
        st.markdown("### 📊 Rate Your Current State (1-10 scale)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 😊 Mood")
            st.markdown("*How positive and optimistic do you feel?*")
            mood = st.slider("Mood Level", 1, 10, 5, key="mood", 
                           help="1 = Very negative, 10 = Extremely positive")
            
            st.markdown("#### ⚡ Energy")
            st.markdown("*How energetic and motivated do you feel?*")
            energy = st.slider("Energy Level", 1, 10, 5, key="energy",
                             help="1 = Very tired, 10 = Extremely energetic")
        
        with col2:
            st.markdown("#### 🎯 Focus")
            st.markdown("*How clear and focused is your mind?*")
            focus = st.slider("Focus Level", 1, 10, 5, key="focus",
                            help="1 = Very distracted, 10 = Laser focused")
            
            st.markdown("#### 🧘‍♂️ Calmness")
            st.markdown("*How calm and peaceful do you feel?*")
            calmness = st.slider("Calmness Level", 1, 10, 5, key="calmness",
                               help="1 = Very stressed, 10 = Completely calm")
        
        # Additional notes
        st.markdown("---")
        st.markdown("### 📝 Additional Notes")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🌟 What's going well?")
            positive_notes = st.text_area("Share what's positive in your life right now", 
                                        placeholder="e.g., I had a great workout this morning, feeling strong!")
        
        with col2:
            st.markdown("#### 🤔 What challenges are you facing?")
            challenge_notes = st.text_area("What's on your mind or causing stress?", 
                                         placeholder="e.g., Work deadline approaching, need to stay focused")
        
        # Sleep quality
        st.markdown("#### 😴 Sleep Quality (1-10)")
        sleep_quality = st.slider("How well did you sleep last night?", 1, 10, 7, key="sleep",
                                help="1 = Terrible sleep, 10 = Perfect sleep")
        
        # Submit button
        st.markdown("---")
        
        if st.button("💾 Save Pre-Match Check", type="primary", use_container_width=True):
            # Save the check data
            check_data = {
                'date': datetime.now().strftime('%Y-%m-%d'),
                'mood': mood,
                'energy': energy,
                'focus': focus,
                'confidence': calmness,  # Map calmness to confidence for Supabase
                'notes': f"Sleep: {sleep_quality}/10. Positive: {positive_notes}. Challenges: {challenge_notes}"
            }
            
            if USE_SUPABASE:
                success = supabase_service.save_pre_match_check(check_data)
            else:
                # For SQLite, use the original format
                sqlite_data = {
                    'mood': mood,
                    'energy': energy,
                    'focus': focus,
                    'calmness': calmness,
                    'sleep_quality': sleep_quality,
                    'positive_notes': positive_notes,
                    'challenge_notes': challenge_notes,
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                success = save_pre_match_check(sqlite_data)
            
            if success:
                st.success("✅ Pre-match check saved successfully!")
                st.session_state.check_completed = True
                st.rerun()
            else:
                st.error("❌ Failed to save pre-match check. Please try again.")
    
    # Show recent trends
    st.markdown("---")
    st.markdown("### 📈 Your Mental State Trends")
    
    if USE_SUPABASE:
        # Get last 7 days of mood data
        end_date = datetime.now().strftime('%Y-%m-%d')
        start_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
        recent_checks = supabase_service.get_pre_match_checks_range(start_date, end_date)
    else:
        recent_checks = get_recent_checks(7)  # Last 7 days
    
    if recent_checks:
        # Create trend chart
        df = []
        for check in recent_checks:
            # Handle both Supabase (confidence) and SQLite (calmness) field names
            calmness_value = check.get('calmness', check.get('confidence', 5))
            df.append({
                'Date': check['date'],
                'Mood': check['mood'],
                'Energy': check['energy'],
                'Focus': check['focus'],
                'Calmness': calmness_value
            })
        
        if df:
            import pandas as pd
            trend_df = pd.DataFrame(df)
            
            # Melt for Altair
            trend_melted = trend_df.melt(id_vars=['Date'], 
                                       var_name='Metric', 
                                       value_name='Score')
            
            # Create line chart
            chart = alt.Chart(trend_melted).mark_line(point=True, strokeWidth=3).add_selection(
                alt.selection_interval()
            ).encode(
                x=alt.X('Date:T', title='Date'),
                y=alt.Y('Score:Q', title='Score (1-10)', scale=alt.Scale(domain=[1, 10])),
                color=alt.Color('Metric:N', scale=alt.Scale(scheme='category10')),
                tooltip=['Date', 'Metric', 'Score']
            ).properties(
                width=600,
                height=300,
                title="Your Mental State Over Time"
            )
            
            st.altair_chart(chart, use_container_width=True)
            
            # Summary stats
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                avg_mood = trend_df['Mood'].mean()
                st.metric("😊 Avg Mood", f"{avg_mood:.1f}", 
                         f"{trend_df['Mood'].iloc[-1] - avg_mood:+.1f}")
            
            with col2:
                avg_energy = trend_df['Energy'].mean()
                st.metric("⚡ Avg Energy", f"{avg_energy:.1f}",
                         f"{trend_df['Energy'].iloc[-1] - avg_energy:+.1f}")
            
            with col3:
                avg_focus = trend_df['Focus'].mean()
                st.metric("🎯 Avg Focus", f"{avg_focus:.1f}",
                         f"{trend_df['Focus'].iloc[-1] - avg_focus:+.1f}")
            
            with col4:
                avg_calmness = trend_df['Calmness'].mean()
                st.metric("🧘‍♂️ Avg Calmness", f"{avg_calmness:.1f}",
                         f"{trend_df['Calmness'].iloc[-1] - avg_calmness:+.1f}")
    else:
        st.info("Complete a few pre-match checks to see your trends!")
    
    # Coach's feedback
    if recent_checks:
        latest_check = recent_checks[0]
        st.markdown("---")
        st.markdown("### 👨‍🏫 Coach Dembélé's Analysis")
        
        # Handle both Supabase (confidence) and SQLite (calmness) field names
        calmness_value = latest_check.get('calmness', latest_check.get('confidence', 5))
        total_score = latest_check['mood'] + latest_check['energy'] + latest_check['focus'] + calmness_value
        
        if total_score >= 35:
            st.success("🏆 **Excellent!** You're in championship form! Keep up the great work!")
        elif total_score >= 28:
            st.info("💪 **Good!** You're performing well. A few small adjustments could make you even stronger!")
        elif total_score >= 20:
            st.warning("⚡ **Room for improvement!** Let's work on boosting your mental game. Try the morning routine!")
        else:
            st.error("🔄 **Time to refocus!** Your mental state needs attention. Start with the basics - hydration, rest, and positive thinking!")
        
        # Specific recommendations
        recommendations = []
        if latest_check['mood'] < 6:
            recommendations.append("😊 Try gratitude journaling or listening to uplifting music")
        if latest_check['energy'] < 6:
            recommendations.append("⚡ Get some sunlight, take a walk, or do light exercise")
        if latest_check['focus'] < 6:
            recommendations.append("🎯 Practice meditation or eliminate distractions")
        if calmness_value < 6:
            recommendations.append("🧘‍♂️ Try deep breathing exercises or progressive muscle relaxation")
        
        if recommendations:
            st.markdown("**Coach's Recommendations:**")
            for rec in recommendations:
                st.markdown(f"• {rec}")



