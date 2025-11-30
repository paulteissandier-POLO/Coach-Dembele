import streamlit as st
from datetime import datetime
import os

# Import database service (Supabase if available, SQLite as fallback)
try:
    from services.supabase_service import supabase_service
    from supabase_config import SUPABASE_URL, SUPABASE_KEY
    USE_SUPABASE = bool(SUPABASE_URL and SUPABASE_KEY and supabase_service.client)
    if not USE_SUPABASE:
        from services.database import save_morning_routine, get_morning_routine_today
except (ImportError, ValueError):
    from services.database import save_morning_routine, get_morning_routine_today
    USE_SUPABASE = False

def show_morning_routine():
    """Display the 3-step morning routine"""
    
    st.markdown("# 🌅 Pre-Match Warm-up")
    st.markdown("### Start your day like a champion with Coach Dembélé's 3-step plan!")
    
    # Check if routine is already completed today
    if USE_SUPABASE:
        today_routine = supabase_service.get_morning_routine_today()
    else:
        today_routine = get_morning_routine_today()
    
    if today_routine:
        st.success("🎉 You've already completed today's morning routine! Great job!")
        st.markdown(f"**Completed at:** {today_routine['completed_at']}")
        
        if st.button("🔄 Do It Again"):
            st.session_state.routine_completed = False
            st.rerun()
    else:
        st.session_state.routine_completed = False
    
    if not st.session_state.get('routine_completed', False):
        # Step 1: Hydration Drill
        st.markdown("---")
        st.markdown("### Step 1: 💧 Hydration Drill")
        st.markdown("""
        **Coach Dembélé says:** "A champion starts their day with proper hydration! 
        Your body is like a high-performance athlete - it needs the right fuel to perform at peak capacity on the pitch."
        """)
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("""
            **The Drill:**
            1. 🥤 Drink a full glass of water (8-12 oz)
            2. ⏰ Wait 5 minutes
            3. 🥤 Drink another glass
            4. ✅ Feel the energy boost!
            """)
        
        with col2:
            hydration_complete = st.checkbox("✅ Hydration Complete", key="hydration")
        
        # Step 2: Warm-up Breath/Stretch
        st.markdown("---")
        st.markdown("### Step 2: 🧘‍♂️ Warm-up Breath & Stretch")
        st.markdown("""
        **Coach Dembélé says:** "Just like players warm up before a match, 
        you need to prepare your mind and body for the day ahead!"
        """)
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("""
            **The Warm-up:**
            1. 🫁 Take 5 deep breaths (4 seconds in, 4 seconds out)
            2. 🤸‍♂️ Do 10 arm circles each direction
            3. 🦵 Touch your toes 5 times
            4. 🧘‍♂️ Stand tall and feel your power!
            """)
        
        with col2:
            warmup_complete = st.checkbox("✅ Warm-up Complete", key="warmup")
        
        # Step 3: Mindset/Gratitude
        st.markdown("---")
        st.markdown("### Step 3: 🧠 Mindset & Gratitude")
        st.markdown("""
        **Coach Dembélé says:** "Champions think like champions! 
        Set your mind for success and appreciate what you have. Every match is a chance to prove yourself!"
        """)
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("""
            **The Mindset Session:**
            1. 🎯 Set one main goal for today
            2. 🙏 Write down 3 things you're grateful for
            3. 💪 Say your personal mantra out loud
            4. 🚀 Visualize your success!
            """)
        
        with col2:
            mindset_complete = st.checkbox("✅ Mindset Complete", key="mindset")
        
        # Goal setting
        st.markdown("#### 🎯 Today's Main Goal")
        daily_goal = st.text_input("What's your main focus today?", placeholder="e.g., Complete the project presentation")
        
        # Gratitude
        st.markdown("#### 🙏 Three Things You're Grateful For")
        col1, col2, col3 = st.columns(3)
        with col1:
            gratitude1 = st.text_input("1.", placeholder="e.g., My health")
        with col2:
            gratitude2 = st.text_input("2.", placeholder="e.g., My family")
        with col3:
            gratitude3 = st.text_input("3.", placeholder="e.g., This opportunity")
        
        # Personal mantra
        st.markdown("#### 💪 Your Personal Mantra")
        mantra = st.text_input("What's your power phrase?", placeholder="e.g., I am capable of achieving anything I set my mind to")
        
        # Complete routine button
        st.markdown("---")
        
        if hydration_complete and warmup_complete and mindset_complete:
            if st.button("🏆 Complete Morning Routine", type="primary", use_container_width=True):
                # Save routine data
                routine_data = {
                    'date': datetime.now().strftime('%Y-%m-%d'),
                    'mood': 8,  # Morning routine completion boosts mood
                    'energy': 8,  # Morning routine completion boosts energy
                    'focus': 8,  # Morning routine completion boosts focus
                    'confidence': 8,  # Morning routine completion boosts confidence
                    'notes': f"Morning routine: Goal: {daily_goal}, Gratitude: {gratitude1}, {gratitude2}, {gratitude3}, Mantra: {mantra}"
                }
                
                if USE_SUPABASE:
                    success = supabase_service.save_morning_routine(routine_data)
                else:
                    # For SQLite, use original format
                    sqlite_data = {
                        'daily_goal': daily_goal,
                        'gratitude1': gratitude1,
                        'gratitude2': gratitude2,
                        'gratitude3': gratitude3,
                        'mantra': mantra,
                        'completed_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    success = save_morning_routine(sqlite_data)
                
                if success:
                    st.session_state.routine_completed = True
                    st.success("🎉 Morning routine completed! You're ready to conquer the day!")
                    st.balloons()
                    st.rerun()
                else:
                    st.error("❌ Failed to save morning routine. Please try again.")
        else:
            st.info("Complete all three steps to finish your morning routine!")
    
    # Progress tracking
    st.markdown("---")
    st.markdown("### 📊 Your Morning Routine Streak")
    
    # This would connect to the database to show actual streak data
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("🔥 Current Streak", "7 days", "2")
    with col2:
        st.metric("📅 This Week", "5/7 days", "1")
    with col3:
        st.metric("🏆 Best Streak", "21 days", "0")
