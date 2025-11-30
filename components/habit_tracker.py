import streamlit as st
import pandas as pd
from datetime import datetime, date, timedelta
import os

# Import database service (Supabase if available, SQLite as fallback)
try:
    from services.supabase_service import supabase_service
    from supabase_config import SUPABASE_URL, SUPABASE_KEY
    USE_SUPABASE = bool(SUPABASE_URL and SUPABASE_KEY and supabase_service.client)
    if not USE_SUPABASE:
        from services.database import (
            save_habit_log, get_habit_logs, get_habit_streaks, 
            get_all_habits, add_custom_habit, update_custom_habit, 
            delete_custom_habit, toggle_habit_active, get_recent_checks
        )
except (ImportError, ValueError):
    from services.database import (
        save_habit_log, get_habit_logs, get_habit_streaks, 
        get_all_habits, add_custom_habit, update_custom_habit, 
        delete_custom_habit, toggle_habit_active, get_recent_checks
    )
    USE_SUPABASE = False

from services.ai_service import ai_coach

def show_habit_tracker():
    """Display the habit tracker with custom habits functionality"""
    
    st.markdown("# 📊 Training Ground")
    st.markdown("### Build your championship habits, one match at a time!")
    
    # Coach Dembélé's message
    st.info("👨‍🏫 **Coach Dembélé says:** 'Champions are made in the daily grind. Every habit you build is like training for the big match!'")
    
    # Create tabs for different sections
    tab1, tab2, tab3 = st.tabs(["🏟️ Today's Match", "⚙️ Manage Habits", "📈 Progress"])
    
    with tab1:
        show_todays_habits()
    
    with tab2:
        show_habit_management()
    
    with tab3:
        show_habit_progress()

def show_todays_habits():
    """Show today's habit tracking interface"""
    
    # Get all habits (custom only now)
    if USE_SUPABASE:
        habits = supabase_service.get_all_habits()
    else:
        habits = get_all_habits()
    
    # Today's date
    today = date.today()
    
    # Check if habits are already logged for today
    if USE_SUPABASE:
        today_logs = supabase_service.get_habit_logs(today.strftime('%Y-%m-%d'))
    else:
        today_logs = get_habit_logs(today.strftime('%Y-%m-%d'))
    logged_habits = [log['habit_id'] for log in today_logs]
    
    st.markdown(f"### 📅 Today's Match - {today.strftime('%B %d, %Y')}")
    
    if not habits:
        st.info("🎯 **No habits yet!** Create your first custom habit in the 'Manage Habits' tab to get started!")
        
        # Show AI-powered habit suggestions
        st.markdown("#### 🤖 AI Coach Suggestions")
        user_profile = get_user_profile_for_ai()
        suggestions = ai_coach.get_habit_suggestions([], user_profile)
        
        if suggestions:
            st.markdown("**Coach Dembélé recommends starting with these habits:**")
            for suggestion in suggestions:
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.markdown(f"**{suggestion['name']}**")
                    st.caption(f"*{suggestion['metaphor']}* - {suggestion['description']}")
                    st.caption(f"💡 {suggestion['reason']}")
                with col2:
                    if st.button("Add", key=f"add_suggestion_{suggestion['name']}"):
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
                            if USE_SUPABASE:
                                success = supabase_service.add_custom_habit(habit_data)
                            else:
                                success = add_custom_habit(habit_data)
                            if success:
                                st.success(f"✅ Added {suggestion['name']}!")
                                st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error adding habit: {str(e)}")
        return
    
    if logged_habits:
        st.success(f"🎉 You've completed {len(logged_habits)} habits today! Keep the momentum going!")
    
    # Habit tracking interface
    st.markdown("#### ⚽ Log Your Habits")
    
    # Create columns for habits
    cols = st.columns(2)
    
    for i, (habit_id, habit_info) in enumerate(habits.items()):
        with cols[i % 2]:
            # Check if already logged
            is_logged = habit_id in logged_habits
            
            if is_logged:
                st.success(f"✅ {habit_info['name']}")
                st.caption(f"*{habit_info['metaphor']}* - Completed!")
                
                if st.button(f"Undo {habit_info['name']}", key=f"undo_{habit_id}"):
                    # Remove the log (this would need to be implemented in database service)
                    st.info("Feature coming soon - habit undo functionality")
            else:
                st.markdown(f"**{habit_info['name']}**")
                st.caption(f"*{habit_info['metaphor']}*")
                st.caption(habit_info['description'])
                
                if st.button(f"Complete {habit_info['name']}", key=f"log_{habit_id}"):
                    # Log the habit
                    habit_data = {
                        'habit_id': habit_id,
                        'date': today.strftime('%Y-%m-%d'),
                        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    }
                    
                    if USE_SUPABASE:
                        success = supabase_service.save_habit_log(habit_data)
                    else:
                        success = save_habit_log(habit_data)
                    st.success(f"✅ {habit_info['name']} logged!")
                    st.rerun()

def show_habit_management():
    """Show habit management interface"""
    
    st.markdown("### ⚙️ Manage Your Habits")
    
    # Create sub-tabs for different management functions
    sub_tab1, sub_tab2, sub_tab3 = st.tabs(["➕ Add New Habit", "✏️ Edit Habits", "🗑️ Delete Habits"])
    
    with sub_tab1:
        show_add_habit_form()
    
    with sub_tab2:
        show_edit_habits()
    
    with sub_tab3:
        show_delete_habits()

def show_add_habit_form():
    """Show form to add new custom habit"""
    
    st.markdown("#### ➕ Add New Custom Habit")
    
    # Popular emojis for habits
    popular_emojis = [
        "⚽", "🏃‍♂️", "💧", "📚", "🧘‍♂️", "🙏", "😴", "🥗", 
        "🎯", "💪", "🔥", "⭐", "🏆", "🎵", "📝", "🌅", 
        "🌙", "🍎", "🏋️‍♂️", "🚴‍♂️", "🏊‍♂️", "🧠", "💡", "🎨",
        "🎸", "📱", "💻", "📖", "✍️", "🎭", "🎪", "🎨"
    ]
    
    # Emoji selection outside of form
    st.markdown("**Choose Emoji:**")
    emoji_cols = st.columns(8)
    selected_emoji = "⚽"  # default
    
    # Initialize session state for emoji selection
    if 'selected_emoji' not in st.session_state:
        st.session_state.selected_emoji = "⚽"
    
    for i, emoji in enumerate(popular_emojis):
        with emoji_cols[i % 8]:
            if st.button(emoji, key=f"emoji_{i}", help=f"Select {emoji}"):
                st.session_state.selected_emoji = emoji
                st.rerun()
    
    # Show selected emoji
    st.markdown(f"**Selected:** {st.session_state.selected_emoji}")
    
    with st.form("add_habit_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            habit_name = st.text_input("Habit Name", placeholder="e.g., Practice Free Kicks")
            habit_coins = st.number_input("Coins Reward", min_value=1, max_value=20, value=5)
        
        with col2:
            habit_description = st.text_area("Description", placeholder="e.g., Practice free kicks for 15 minutes")
            habit_metaphor = st.text_input("Soccer Metaphor", placeholder="e.g., Set piece practice")
        
        submitted = st.form_submit_button("Add Habit", type="primary")
        
        if submitted:
            if habit_name and habit_description:
                # Generate unique habit ID
                habit_id = f"custom_{habit_name.lower().replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                
                habit_data = {
                    'habit_id': habit_id,
                    'name': f"{st.session_state.selected_emoji} {habit_name}",
                    'description': habit_description,
                    'emoji': st.session_state.selected_emoji,
                    'metaphor': habit_metaphor,
                    'coins': habit_coins
                }
                
                try:
                    if USE_SUPABASE:
                        success = supabase_service.add_custom_habit(habit_data)
                    else:
                        success = add_custom_habit(habit_data)
                    if success:
                        st.success(f"✅ Added new habit: {st.session_state.selected_emoji} {habit_name}")
                        st.rerun()
                except Exception as e:
                    st.error(f"❌ Error adding habit: {str(e)}")
            else:
                st.error("Please fill in at least the habit name and description.")

def show_edit_habits():
    """Show interface to edit existing habits"""
    
    st.markdown("#### ✏️ Edit Your Habits")
    
    if USE_SUPABASE:
        habits = supabase_service.get_all_habits()
    else:
        habits = get_all_habits()
    custom_habits = {k: v for k, v in habits.items() if not v.get('is_default', True)}
    
    if not custom_habits:
        st.info("No custom habits to edit. Add some habits first!")
        return
    
    # Popular emojis for habits
    popular_emojis = [
        "⚽", "🏃‍♂️", "💧", "📚", "🧘‍♂️", "🙏", "😴", "🥗", 
        "🎯", "💪", "🔥", "⭐", "🏆", "🎵", "📝", "🌅", 
        "🌙", "🍎", "🏋️‍♂️", "🚴‍♂️", "🏊‍♂️", "🧠", "💡", "🎨",
        "🎸", "📱", "💻", "📖", "✍️", "🎭", "🎪", "🎨"
    ]
    
    for habit_id, habit_info in custom_habits.items():
        with st.expander(f"Edit {habit_info['name']}"):
            # Emoji selection outside of form
            st.markdown("**Choose Emoji:**")
            emoji_cols = st.columns(8)
            current_emoji = habit_info.get('emoji', '⚽')
            
            # Initialize session state for this habit's emoji selection
            edit_key = f"edit_emoji_{habit_id}"
            if edit_key not in st.session_state:
                st.session_state[edit_key] = current_emoji
            
            for i, emoji in enumerate(popular_emojis):
                with emoji_cols[i % 8]:
                    if st.button(emoji, key=f"edit_emoji_{habit_id}_{i}", help=f"Select {emoji}"):
                        st.session_state[edit_key] = emoji
                        st.rerun()
            
            # Show selected emoji
            st.markdown(f"**Selected:** {st.session_state[edit_key]}")
            
            with st.form(f"edit_habit_{habit_id}"):
                col1, col2 = st.columns(2)
                
                with col1:
                    new_name = st.text_input("Habit Name", value=habit_info['name'].split(' ', 1)[1] if ' ' in habit_info['name'] else habit_info['name'])
                    new_coins = st.number_input("Coins Reward", min_value=1, max_value=20, value=habit_info.get('coins', 5))
                
                with col2:
                    new_description = st.text_area("Description", value=habit_info.get('description', ''))
                    new_metaphor = st.text_input("Soccer Metaphor", value=habit_info.get('metaphor', ''))
                
                col1, col2 = st.columns(2)
                with col1:
                    if st.form_submit_button("Update Habit", type="primary"):
                        updated_data = {
                            'name': f"{st.session_state[edit_key]} {new_name}",
                            'description': new_description,
                            'emoji': st.session_state[edit_key],
                            'metaphor': new_metaphor,
                            'coins': new_coins
                        }
                        
                        try:
                            if USE_SUPABASE:
                                success = supabase_service.update_custom_habit(habit_id, updated_data)
                            else:
                                success = update_custom_habit(habit_id, updated_data)
                            st.success("✅ Habit updated successfully!")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error updating habit: {str(e)}")
                
                with col2:
                    if st.form_submit_button("Toggle Active/Inactive"):
                        try:
                            current_status = habit_info.get('is_active', True)
                            if USE_SUPABASE:
                                success = supabase_service.toggle_habit_active(habit_id, not current_status)
                            else:
                                success = toggle_habit_active(habit_id, not current_status)
                            st.success(f"✅ Habit {'activated' if not current_status else 'deactivated'}!")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error toggling habit: {str(e)}")

def show_delete_habits():
    """Show interface to delete custom habits"""
    
    st.markdown("#### 🗑️ Delete Custom Habits")
    
    if USE_SUPABASE:
        habits = supabase_service.get_all_habits()
    else:
        habits = get_all_habits()
    custom_habits = {k: v for k, v in habits.items() if not v.get('is_default', True)}
    
    if not custom_habits:
        st.info("No custom habits to delete.")
        return
    
    st.warning("⚠️ **Warning:** Deleting a habit will remove all its history and cannot be undone!")
    
    for habit_id, habit_info in custom_habits.items():
        col1, col2, col3 = st.columns([3, 1, 1])
        
        with col1:
            st.write(f"**{habit_info['name']}**")
            st.caption(habit_info.get('description', ''))
        
        with col2:
            if st.button(f"Delete", key=f"delete_{habit_id}", type="secondary"):
                try:
                    if USE_SUPABASE:
                        success = supabase_service.delete_custom_habit(habit_id)
                    else:
                        success = delete_custom_habit(habit_id)
                    st.success("✅ Habit deleted!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error deleting habit: {str(e)}")
        
        with col3:
            status = "Active" if habit_info.get('is_active', True) else "Inactive"
            st.write(f"Status: {status}")

def show_habit_progress():
    """Show habit progress and streaks"""
    
    st.markdown("### 📈 Your Training Progress")
    
    # Current streaks
    st.markdown("#### 🔥 Current Streaks")
    
    if USE_SUPABASE:
        streaks = supabase_service.get_habit_streaks()
        habits = supabase_service.get_all_habits()
    else:
        streaks = get_habit_streaks()
        habits = get_all_habits()
    
    if not habits:
        st.info("🎯 **No habits yet!** Create your first custom habit to start tracking progress!")
        return
    
    if streaks:
        col1, col2, col3, col4 = st.columns(4)
        
        for i, (habit_id, streak_data) in enumerate(streaks.items()):
            if i < 4:  # Show top 4 streaks
                with [col1, col2, col3, col4][i]:
                    habit_name = habits.get(habit_id, {}).get('name', habit_id)
                    current_streak = streak_data.get('current_streak', 0)
                    best_streak = streak_data.get('best_streak', 0)
                    
                    st.metric(
                        habit_name,
                        f"{current_streak} days",
                        f"Best: {best_streak}"
                    )
    else:
        st.info("Start logging habits to build your streaks!")
    
    # Weekly overview
    st.markdown("#### 📊 This Week's Performance")
    
    # Get this week's data
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    week_dates = [week_start + timedelta(days=i) for i in range(7)]
    
    # Create weekly heatmap
    week_data = []
    for date_obj in week_dates:
        date_str = date_obj.strftime('%Y-%m-%d')
        if USE_SUPABASE:
            day_logs = supabase_service.get_habit_logs(date_str)
        else:
            day_logs = get_habit_logs(date_str)
        completed_habits = len(day_logs)
        total_habits = len(habits)
        completion_rate = (completed_habits / total_habits) * 100 if total_habits > 0 else 0
        
        week_data.append({
            'Date': date_obj.strftime('%a'),
            'Completion': completion_rate,
            'Habits': completed_habits,
            'Total': total_habits
        })
    
    if week_data:
        import altair as alt
        
        # Create heatmap
        heatmap_data = pd.DataFrame(week_data)
        
        chart = alt.Chart(heatmap_data).mark_rect().encode(
            x=alt.X('Date:O', title='Day of Week'),
            color=alt.Color('Completion:Q', 
                          scale=alt.Scale(domain=[0, 100], scheme='greenblue'),
                          title='Completion %'),
            tooltip=['Date', 'Habits', 'Total', 'Completion']
        ).properties(
            width=400,
            height=100,
            title="Weekly Habit Completion Heatmap"
        )
        
        st.altair_chart(chart, use_container_width=True)
        
        # Show daily breakdown
        st.markdown("#### Daily Breakdown")
        for day_data in week_data:
            col1, col2, col3 = st.columns([2, 1, 1])
            with col1:
                st.write(f"**{day_data['Date']}**")
            with col2:
                st.write(f"{day_data['Habits']}/{day_data['Total']} habits")
            with col3:
                if day_data['Completion'] >= 80:
                    st.success(f"{day_data['Completion']:.0f}%")
                elif day_data['Completion'] >= 50:
                    st.warning(f"{day_data['Completion']:.0f}%")
                else:
                    st.error(f"{day_data['Completion']:.0f}%")
    
    # Season progress (monthly)
    st.markdown("#### 🏆 Season Progress")
    
    # Get this month's data
    month_start = today.replace(day=1)
    month_days = (today - month_start).days + 1
    
    # Calculate monthly stats
    monthly_logs = []
    for i in range(month_days):
        check_date = month_start + timedelta(days=i)
        day_logs = get_habit_logs(check_date.strftime('%Y-%m-%d'))
        monthly_logs.extend(day_logs)
    
    total_monthly_habits = len(monthly_logs)
    unique_days = len(set(log['date'] for log in monthly_logs))
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("📅 Days Active", f"{unique_days}/{month_days}")
    
    with col2:
        st.metric("⚽ Total Habits", total_monthly_habits)
    
    with col3:
        avg_daily = total_monthly_habits / month_days if month_days > 0 else 0
        st.metric("📊 Daily Average", f"{avg_daily:.1f}")
    
    # Coach's motivation
    if total_monthly_habits > 0:
        if avg_daily >= 6:
            st.success("🏆 **Championship Level!** You're performing like a true champion!")
        elif avg_daily >= 4:
            st.info("💪 **Strong Performance!** You're building excellent habits!")
        elif avg_daily >= 2:
            st.warning("⚡ **Good Start!** Keep building momentum!")
        else:
            st.error("🔄 **Time to Step Up!** Every champion started somewhere - keep going!")

def get_user_profile_for_ai():
    """Get user profile data for AI analysis"""
    today = date.today().strftime('%Y-%m-%d')
    
    # Get recent mood data
    if USE_SUPABASE:
        end_date = datetime.now().strftime('%Y-%m-%d')
        start_date = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
        recent_checks = supabase_service.get_pre_match_checks_range(start_date, end_date)
    else:
        recent_checks = get_recent_checks(1)
    
    mood = recent_checks[0]['mood'] if recent_checks else 5
    energy = recent_checks[0]['energy'] if recent_checks else 5
    
    # Get current habits
    if USE_SUPABASE:
        habits = supabase_service.get_all_habits()
    else:
        habits = get_all_habits()
    
    return {
        'mood': mood,
        'energy': energy,
        'habits_count': len(habits),
        'time_of_day': datetime.now().hour
    }