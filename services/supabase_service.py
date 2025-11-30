"""
Supabase Database Service for Training Ground App
Handles all database operations with Supabase
"""

import os
from datetime import datetime, date
from typing import List, Dict, Optional
from supabase_config import get_supabase_client, TABLES, TABLE_SCHEMAS

class SupabaseService:
    """Supabase database service"""
    
    def __init__(self):
        try:
            self.client = get_supabase_client()
        except ValueError as e:
            print(f"Supabase not configured: {e}")
            self.client = None
    
    def create_tables(self):
        """Create tables in Supabase (run this once)"""
        print("Creating Supabase tables...")
        # Note: Tables need to be created manually in Supabase dashboard
        # This is just a reference for the SQL commands
        for table_name, schema in TABLE_SCHEMAS.items():
            print(f"Table {table_name} schema:")
            for column, definition in schema.items():
                print(f"  {column}: {definition}")
            print()
    
    # Habit operations
    def add_habit(self, habit_data: Dict) -> Dict:
        """Add a new habit"""
        if not self.client:
            return None
        try:
            result = self.client.table(TABLES['habits']).insert(habit_data).execute()
            return result.data[0] if result.data else None
        except Exception as e:
            print(f"Error adding habit: {e}")
            return None
    
    def get_all_habits(self) -> List[Dict]:
        """Get all habits"""
        try:
            result = self.client.table(TABLES['habits']).select("*").execute()
            return result.data or []
        except Exception as e:
            print(f"Error getting habits: {e}")
            return []
    
    def update_habit(self, habit_id: str, updates: Dict) -> bool:
        """Update a habit"""
        try:
            result = self.client.table(TABLES['habits']).update(updates).eq('id', habit_id).execute()
            return len(result.data) > 0
        except Exception as e:
            print(f"Error updating habit: {e}")
            return False
    
    def delete_habit(self, habit_id: str) -> bool:
        """Delete a habit"""
        try:
            result = self.client.table(TABLES['habits']).delete().eq('id', habit_id).execute()
            return len(result.data) > 0
        except Exception as e:
            print(f"Error deleting habit: {e}")
            return False
    
    # Habit log operations
    def log_habit(self, habit_id: str, date_str: str, completed: bool = True, notes: str = "") -> bool:
        """Log a habit completion"""
        try:
            log_data = {
                'habit_id': habit_id,
                'date': date_str,
                'completed': completed,
                'notes': notes
            }
            result = self.client.table(TABLES['habit_logs']).insert(log_data).execute()
            return len(result.data) > 0
        except Exception as e:
            print(f"Error logging habit: {e}")
            return False
    
    def get_habit_logs(self, date_str: str) -> List[Dict]:
        """Get habit logs for a specific date"""
        try:
            result = self.client.table(TABLES['habit_logs']).select("*").eq('date', date_str).execute()
            return result.data or []
        except Exception as e:
            print(f"Error getting habit logs: {e}")
            return []
    
    def get_habit_logs_range(self, start_date: str, end_date: str) -> List[Dict]:
        """Get habit logs for a date range"""
        try:
            result = self.client.table(TABLES['habit_logs']).select("*").gte('date', start_date).lte('date', end_date).execute()
            return result.data or []
        except Exception as e:
            print(f"Error getting habit logs range: {e}")
            return []
    
    # Pre-match check operations
    def save_pre_match_check(self, check_data: Dict) -> bool:
        """Save pre-match check data"""
        try:
            result = self.client.table(TABLES['pre_match_checks']).upsert(check_data).execute()
            return len(result.data) > 0
        except Exception as e:
            print(f"Error saving pre-match check: {e}")
            return False
    
    def get_pre_match_checks(self, date_str: str) -> List[Dict]:
        """Get pre-match checks for a specific date"""
        try:
            result = self.client.table(TABLES['pre_match_checks']).select("*").eq('date', date_str).execute()
            return result.data or []
        except Exception as e:
            print(f"Error getting pre-match checks: {e}")
            return []
    
    def get_pre_match_checks_range(self, start_date: str, end_date: str) -> List[Dict]:
        """Get pre-match checks for a date range"""
        try:
            result = self.client.table(TABLES['pre_match_checks']).select("*").gte('date', start_date).lte('date', end_date).execute()
            return result.data or []
        except Exception as e:
            print(f"Error getting pre-match checks range: {e}")
            return []
    
    # Rewards operations
    def add_reward(self, reward_data: Dict) -> Dict:
        """Add a new reward"""
        try:
            result = self.client.table(TABLES['rewards']).insert(reward_data).execute()
            return result.data[0] if result.data else None
        except Exception as e:
            print(f"Error adding reward: {e}")
            return None
    
    def get_rewards(self) -> List[Dict]:
        """Get all rewards"""
        try:
            result = self.client.table(TABLES['rewards']).select("*").execute()
            return result.data or []
        except Exception as e:
            print(f"Error getting rewards: {e}")
            return []
    
    def purchase_reward(self, reward_id: int) -> bool:
        """Purchase a reward"""
        try:
            result = self.client.table(TABLES['rewards']).update({
                'purchased': True,
                'purchased_at': datetime.now().isoformat()
            }).eq('id', reward_id).execute()
            return len(result.data) > 0
        except Exception as e:
            print(f"Error purchasing reward: {e}")
            return False
    
    # Badges operations
    def add_badge(self, badge_data: Dict) -> Dict:
        """Add a new badge"""
        try:
            result = self.client.table(TABLES['badges']).insert(badge_data).execute()
            return result.data[0] if result.data else None
        except Exception as e:
            print(f"Error adding badge: {e}")
            return None
    
    def get_badges(self) -> List[Dict]:
        """Get all badges"""
        try:
            result = self.client.table(TABLES['badges']).select("*").execute()
            return result.data or []
        except Exception as e:
            print(f"Error getting badges: {e}")
            return []
    
    def earn_badge(self, badge_id: int) -> bool:
        """Earn a badge"""
        try:
            result = self.client.table(TABLES['badges']).update({
                'earned': True,
                'earned_at': datetime.now().isoformat()
            }).eq('id', badge_id).execute()
            return len(result.data) > 0
        except Exception as e:
            print(f"Error earning badge: {e}")
            return False
    
    # Analytics operations
    def get_user_stats(self) -> Dict:
        """Get user statistics"""
        if not self.client:
            return {
                'total_habits': 0,
                'total_logs': 0,
                'avg_mood': 5,
                'avg_energy': 5,
                'recent_checks': 0
            }
        
        try:
            # Get total habits
            habits_result = self.client.table(TABLES['habits']).select("id", count="exact").execute()
            total_habits = habits_result.count or 0
            
            # Get total habit logs
            logs_result = self.client.table(TABLES['habit_logs']).select("id", count="exact").execute()
            total_logs = logs_result.count or 0
            
            # Get recent mood data
            mood_result = self.client.table(TABLES['pre_match_checks']).select("mood, energy").order('date', desc=True).limit(30).execute()
            recent_moods = mood_result.data or []
            
            avg_mood = sum(m['mood'] for m in recent_moods) / len(recent_moods) if recent_moods else 5
            avg_energy = sum(m['energy'] for m in recent_moods) / len(recent_moods) if recent_moods else 5
            
            return {
                'total_habits': total_habits,
                'total_logs': total_logs,
                'avg_mood': avg_mood,
                'avg_energy': avg_energy,
                'recent_checks': len(recent_moods)
            }
        except Exception as e:
            print(f"Error getting user stats: {e}")
            return {
                'total_habits': 0,
                'total_logs': 0,
                'avg_mood': 5,
                'avg_energy': 5,
                'recent_checks': 0
            }
    
    # Morning routine operations
    def save_morning_routine(self, routine_data: Dict) -> bool:
        """Save morning routine completion"""
        if not self.client:
            return False
        try:
            # For now, we'll use the pre_match_checks table to store morning routine data
            # You could create a separate morning_routines table if needed
            result = self.client.table(TABLES['pre_match_checks']).upsert({
                'date': routine_data['date'],
                'mood': routine_data.get('mood', 5),
                'energy': routine_data.get('energy', 5),
                'focus': routine_data.get('focus', 5),
                'confidence': routine_data.get('confidence', 5),
                'notes': f"Morning routine completed: {routine_data.get('notes', '')}"
            }).execute()
            return len(result.data) > 0
        except Exception as e:
            print(f"Error saving morning routine: {e}")
            return False
    
    def get_morning_routine_today(self) -> Optional[Dict]:
        """Get today's morning routine"""
        if not self.client:
            return None
        try:
            today = datetime.now().strftime('%Y-%m-%d')
            result = self.client.table(TABLES['pre_match_checks']).select("*").eq('date', today).execute()
            if result.data and len(result.data) > 0:
                return {
                    'completed_at': result.data[0].get('created_at', 'Today'),
                    'notes': result.data[0].get('notes', '')
                }
            return None
        except Exception as e:
            print(f"Error getting morning routine: {e}")
            return None
    
    # Additional habit functions for compatibility
    def save_habit_log(self, habit_data: Dict) -> bool:
        """Save habit log (alias for log_habit)"""
        return self.log_habit(
            habit_data.get('habit_id', ''),
            habit_data.get('date', ''),
            habit_data.get('completed', True),
            habit_data.get('notes', '')
        )
    
    def get_habit_streaks(self) -> List[Dict]:
        """Get habit streaks (simplified version)"""
        if not self.client:
            return []
        try:
            # This is a simplified version - you might want to implement proper streak calculation
            result = self.client.table(TABLES['habit_logs']).select("habit_id, date").order('date', desc=True).execute()
            return result.data or []
        except Exception as e:
            print(f"Error getting habit streaks: {e}")
            return []
    
    def add_custom_habit(self, habit_data: Dict) -> bool:
        """Add custom habit (alias for add_habit)"""
        result = self.add_habit(habit_data)
        return result is not None
    
    def update_custom_habit(self, habit_id: str, updates: Dict) -> bool:
        """Update custom habit (alias for update_habit)"""
        return self.update_habit(habit_id, updates)
    
    def delete_custom_habit(self, habit_id: str) -> bool:
        """Delete custom habit (alias for delete_habit)"""
        return self.delete_habit(habit_id)
    
    def toggle_habit_active(self, habit_id: str, active: bool) -> bool:
        """Toggle habit active status"""
        return self.update_habit(habit_id, {'active': active})

# Global Supabase service instance
supabase_service = SupabaseService()
