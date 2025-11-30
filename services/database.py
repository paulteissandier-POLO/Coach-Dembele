import sqlite3
import os
from datetime import datetime, date
from typing import List, Dict, Optional

DATABASE_PATH = "training_ground.db"

def init_database():
    """Initialize the SQLite database with all required tables"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Create morning_routines table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS morning_routines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            daily_goal TEXT,
            gratitude1 TEXT,
            gratitude2 TEXT,
            gratitude3 TEXT,
            mantra TEXT,
            completed_at TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create pre_match_checks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pre_match_checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            mood INTEGER NOT NULL,
            energy INTEGER NOT NULL,
            focus INTEGER NOT NULL,
            calmness INTEGER NOT NULL,
            sleep_quality INTEGER,
            positive_notes TEXT,
            challenge_notes TEXT,
            timestamp TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create habit_logs table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS habit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            habit_id TEXT NOT NULL,
            date TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create user_stats table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            coins INTEGER DEFAULT 0,
            total_habits INTEGER DEFAULT 0,
            total_days INTEGER DEFAULT 0,
            best_streak INTEGER DEFAULT 0,
            current_streak INTEGER DEFAULT 0,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create user_badges table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_badges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            badge_id TEXT NOT NULL,
            earned_at TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create custom_habits table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS custom_habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            habit_id TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            description TEXT,
            emoji TEXT,
            metaphor TEXT,
            coins INTEGER DEFAULT 5,
            is_active BOOLEAN DEFAULT 1,
            sort_order INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Initialize user stats if not exists
    cursor.execute("SELECT COUNT(*) FROM user_stats")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO user_stats (coins, total_habits, total_days, best_streak, current_streak) VALUES (0, 0, 0, 0, 0)")
    
    conn.commit()
    conn.close()

def save_morning_routine(data: Dict):
    """Save morning routine data"""
    
    max_retries = 3
    for attempt in range(max_retries):
        try:
            conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
            cursor = conn.cursor()
            
            today = date.today().strftime('%Y-%m-%d')
            
            # Check if routine already exists for today
            cursor.execute("SELECT id FROM morning_routines WHERE date = ?", (today,))
            existing = cursor.fetchone()
            
            if existing:
                # Update existing routine
                cursor.execute("""
                    UPDATE morning_routines 
                    SET daily_goal = ?, gratitude1 = ?, gratitude2 = ?, gratitude3 = ?, 
                        mantra = ?, completed_at = ?
                    WHERE date = ?
                """, (data['daily_goal'], data['gratitude1'], data['gratitude2'], 
                      data['gratitude3'], data['mantra'], data['completed_at'], today))
            else:
                # Insert new routine
                cursor.execute("""
                    INSERT INTO morning_routines (date, daily_goal, gratitude1, gratitude2, gratitude3, mantra, completed_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (today, data['daily_goal'], data['gratitude1'], data['gratitude2'], 
                      data['gratitude3'], data['mantra'], data['completed_at']))
            
            # Award coins for morning routine (inline to avoid nested connections)
            cursor.execute("UPDATE user_stats SET coins = coins + ?", (10,))
            
            conn.commit()
            conn.close()
            break  # Success, exit retry loop
            
        except sqlite3.OperationalError as e:
            if "database is locked" in str(e) and attempt < max_retries - 1:
                import time
                time.sleep(0.1 * (attempt + 1))  # Increasing delay
                continue
            else:
                raise e

def get_morning_routine_today() -> Optional[Dict]:
    """Get today's morning routine"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    today = date.today().strftime('%Y-%m-%d')
    cursor.execute("SELECT * FROM morning_routines WHERE date = ?", (today,))
    result = cursor.fetchone()
    
    conn.close()
    
    if result:
        return {
            'id': result[0],
            'date': result[1],
            'daily_goal': result[2],
            'gratitude1': result[3],
            'gratitude2': result[4],
            'gratitude3': result[5],
            'mantra': result[6],
            'completed_at': result[7]
        }
    return None

def get_morning_routines(date_str: str = None) -> List[Dict]:
    """Get morning routines for a specific date or all routines"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    if date_str:
        cursor.execute("SELECT * FROM morning_routines WHERE date = ?", (date_str,))
    else:
        cursor.execute("SELECT * FROM morning_routines ORDER BY date DESC")
    
    results = cursor.fetchall()
    conn.close()
    
    routines = []
    for result in results:
        routines.append({
            'id': result[0],
            'date': result[1],
            'daily_goal': result[2],
            'gratitude1': result[3],
            'gratitude2': result[4],
            'gratitude3': result[5],
            'mantra': result[6],
            'completed_at': result[7]
        })
    
    return routines

def save_pre_match_check(data: Dict):
    """Save pre-match check data"""
    
    max_retries = 3
    for attempt in range(max_retries):
        try:
            conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
            cursor = conn.cursor()
            
            today = date.today().strftime('%Y-%m-%d')
            
            # Check if check already exists for today
            cursor.execute("SELECT id FROM pre_match_checks WHERE date = ?", (today,))
            existing = cursor.fetchone()
            
            if existing:
                # Update existing check
                cursor.execute("""
                    UPDATE pre_match_checks 
                    SET mood = ?, energy = ?, focus = ?, calmness = ?, sleep_quality = ?,
                        positive_notes = ?, challenge_notes = ?, timestamp = ?
                    WHERE date = ?
                """, (data['mood'], data['energy'], data['focus'], data['calmness'], 
                      data['sleep_quality'], data['positive_notes'], data['challenge_notes'], 
                      data['timestamp'], today))
            else:
                # Insert new check
                cursor.execute("""
                    INSERT INTO pre_match_checks (date, mood, energy, focus, calmness, sleep_quality, positive_notes, challenge_notes, timestamp)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (today, data['mood'], data['energy'], data['focus'], data['calmness'], 
                      data['sleep_quality'], data['positive_notes'], data['challenge_notes'], data['timestamp']))
            
            # Award coins for pre-match check (inline to avoid nested connections)
            cursor.execute("UPDATE user_stats SET coins = coins + ?", (5,))
            
            conn.commit()
            conn.close()
            break  # Success, exit retry loop
            
        except sqlite3.OperationalError as e:
            if "database is locked" in str(e) and attempt < max_retries - 1:
                import time
                time.sleep(0.1 * (attempt + 1))  # Increasing delay
                continue
            else:
                raise e

def get_pre_match_checks(date_str: str = None) -> List[Dict]:
    """Get pre-match checks for a specific date or recent checks"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    if date_str:
        cursor.execute("SELECT * FROM pre_match_checks WHERE date = ?", (date_str,))
    else:
        cursor.execute("SELECT * FROM pre_match_checks ORDER BY date DESC LIMIT 30")
    
    results = cursor.fetchall()
    conn.close()
    
    checks = []
    for result in results:
        checks.append({
            'id': result[0],
            'date': result[1],
            'mood': result[2],
            'energy': result[3],
            'focus': result[4],
            'calmness': result[5],
            'sleep_quality': result[6],
            'positive_notes': result[7],
            'challenge_notes': result[8],
            'timestamp': result[9]
        })
    
    return checks

def get_recent_checks(limit: int = 7) -> List[Dict]:
    """Get recent pre-match checks"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM pre_match_checks ORDER BY date DESC LIMIT ?", (limit,))
    results = cursor.fetchall()
    conn.close()
    
    checks = []
    for result in results:
        checks.append({
            'id': result[0],
            'date': result[1],
            'mood': result[2],
            'energy': result[3],
            'focus': result[4],
            'calmness': result[5],
            'sleep_quality': result[6],
            'positive_notes': result[7],
            'challenge_notes': result[8],
            'timestamp': result[9]
        })
    
    return checks

def save_habit_log(data: Dict):
    """Save habit log data"""
    
    max_retries = 3
    for attempt in range(max_retries):
        try:
            conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
            cursor = conn.cursor()
            
            # Check if habit already logged for today
            cursor.execute("""
                SELECT id FROM habit_logs 
                WHERE habit_id = ? AND date = ?
            """, (data['habit_id'], data['date']))
            
            existing = cursor.fetchone()
            
            if not existing:
                # Insert new habit log
                cursor.execute("""
                    INSERT INTO habit_logs (habit_id, date, timestamp)
                    VALUES (?, ?, ?)
                """, (data['habit_id'], data['date'], data['timestamp']))
                
                # Award coins for habit completion (inline to avoid nested connections)
                cursor.execute("UPDATE user_stats SET coins = coins + ?", (5,))
            
            conn.commit()
            conn.close()
            break  # Success, exit retry loop
            
        except sqlite3.OperationalError as e:
            if "database is locked" in str(e) and attempt < max_retries - 1:
                import time
                time.sleep(0.1 * (attempt + 1))  # Increasing delay
                continue
            else:
                raise e

def get_habit_logs(date_str: str = None) -> List[Dict]:
    """Get habit logs for a specific date or all logs"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    if date_str:
        cursor.execute("SELECT * FROM habit_logs WHERE date = ?", (date_str,))
    else:
        cursor.execute("SELECT * FROM habit_logs ORDER BY date DESC")
    
    results = cursor.fetchall()
    conn.close()
    
    logs = []
    for result in results:
        logs.append({
            'id': result[0],
            'habit_id': result[1],
            'date': result[2],
            'timestamp': result[3]
        })
    
    return logs

def get_habit_streaks() -> Dict:
    """Get current habit streaks"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Get all habit logs grouped by habit
    cursor.execute("""
        SELECT habit_id, date FROM habit_logs 
        ORDER BY habit_id, date DESC
    """)
    
    results = cursor.fetchall()
    conn.close()
    
    # Calculate streaks for each habit
    streaks = {}
    current_habit = None
    current_streak = 0
    best_streak = 0
    last_date = None
    
    for habit_id, log_date in results:
        if habit_id != current_habit:
            if current_habit:
                streaks[current_habit] = {
                    'current_streak': current_streak,
                    'best_streak': best_streak
                }
            current_habit = habit_id
            current_streak = 1
            best_streak = 1
            last_date = log_date
        else:
            # Check if dates are consecutive
            from datetime import datetime, timedelta
            current_date = datetime.strptime(log_date, '%Y-%m-%d').date()
            last_date_obj = datetime.strptime(last_date, '%Y-%m-%d').date()
            
            if (last_date_obj - current_date).days == 1:
                current_streak += 1
                best_streak = max(best_streak, current_streak)
            else:
                current_streak = 1
            
            last_date = log_date
    
    # Add the last habit
    if current_habit:
        streaks[current_habit] = {
            'current_streak': current_streak,
            'best_streak': best_streak
        }
    
    return streaks

def get_user_coins() -> int:
    """Get user's current coin balance"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT coins FROM user_stats LIMIT 1")
    result = cursor.fetchone()
    conn.close()
    
    return result[0] if result else 0

def add_user_coins(amount: int):
    """Add coins to user's balance"""
    
    conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
    cursor = conn.cursor()
    
    try:
        cursor.execute("UPDATE user_stats SET coins = coins + ?", (amount,))
        conn.commit()
    except sqlite3.OperationalError as e:
        if "database is locked" in str(e):
            # Retry once after a short delay
            import time
            time.sleep(0.1)
            cursor.execute("UPDATE user_stats SET coins = coins + ?", (amount,))
            conn.commit()
        else:
            raise e
    finally:
        conn.close()

def get_user_badges() -> List[str]:
    """Get list of user's earned badges"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT badge_id FROM user_badges")
    results = cursor.fetchall()
    conn.close()
    
    return [result[0] for result in results]

def add_user_badge(badge_id: str):
    """Add a badge to user's collection"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Check if badge already exists
    cursor.execute("SELECT id FROM user_badges WHERE badge_id = ?", (badge_id,))
    existing = cursor.fetchone()
    
    if not existing:
        cursor.execute("""
            INSERT INTO user_badges (badge_id, earned_at)
            VALUES (?, ?)
        """, (badge_id, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
        
        # Award coins for new badge
        add_user_coins(25)
    
    conn.commit()
    conn.close()

def update_user_stats():
    """Update user statistics"""
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Calculate total habits
    cursor.execute("SELECT COUNT(*) FROM habit_logs")
    total_habits = cursor.fetchone()[0]
    
    # Calculate total days
    cursor.execute("SELECT COUNT(DISTINCT date) FROM habit_logs")
    total_days = cursor.fetchone()[0]
    
    # Calculate current streak
    cursor.execute("SELECT date FROM habit_logs ORDER BY date DESC")
    dates = [row[0] for row in cursor.fetchall()]
    
    current_streak = 0
    best_streak = 0
    temp_streak = 0
    
    if dates:
        from datetime import datetime, timedelta
        today = date.today()
        
        # Calculate current streak
        for i, date_str in enumerate(dates):
            log_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            if i == 0:
                if log_date == today or log_date == today - timedelta(days=1):
                    current_streak = 1
                    temp_streak = 1
            else:
                prev_date = datetime.strptime(dates[i-1], '%Y-%m-%d').date()
                if (prev_date - log_date).days == 1:
                    temp_streak += 1
                    if i == 0 or log_date == today or log_date == today - timedelta(days=1):
                        current_streak = temp_streak
                else:
                    best_streak = max(best_streak, temp_streak)
                    temp_streak = 1
        
        best_streak = max(best_streak, temp_streak)
    
    # Update user stats
    cursor.execute("""
        UPDATE user_stats 
        SET total_habits = ?, total_days = ?, current_streak = ?, best_streak = ?
    """, (total_habits, total_days, current_streak, best_streak))
    
    conn.commit()
    conn.close()

# Custom Habits Functions
def get_all_habits():
    """Get all habits (default + custom)"""
    from config import DEFAULT_HABITS
    
    # Get default habits
    all_habits = DEFAULT_HABITS.copy()
    
    # Get custom habits from database
    try:
        conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT habit_id, name, description, emoji, metaphor, coins, is_active, sort_order
            FROM custom_habits 
            WHERE is_active = 1
            ORDER BY sort_order, created_at
        """)
        
        custom_habits = cursor.fetchall()
        conn.close()
        
        # Add custom habits to the list
        for habit in custom_habits:
            habit_id, name, description, emoji, metaphor, coins, is_active, sort_order = habit
            all_habits[habit_id] = {
                'name': name,
                'description': description or '',
                'metaphor': metaphor or '',
                'coins': coins,
                'is_default': False,
                'emoji': emoji or '⚽',
                'is_active': bool(is_active),
                'sort_order': sort_order
            }
    except sqlite3.OperationalError:
        # Table doesn't exist yet, just return default habits
        pass
    
    return all_habits

def add_custom_habit(habit_data):
    """Add a new custom habit"""
    try:
        conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
        cursor = conn.cursor()
        
        # Get next sort order
        cursor.execute("SELECT MAX(sort_order) FROM custom_habits")
        max_order = cursor.fetchone()[0] or 0
        
        cursor.execute("""
            INSERT INTO custom_habits (habit_id, name, description, emoji, metaphor, coins, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            habit_data['habit_id'],
            habit_data['name'],
            habit_data.get('description', ''),
            habit_data.get('emoji', '⚽'),
            habit_data.get('metaphor', ''),
            habit_data.get('coins', 5),
            max_order + 1
        ))
        
        conn.commit()
        conn.close()
    except sqlite3.OperationalError as e:
        raise Exception(f"Database error: {str(e)}")

def update_custom_habit(habit_id, habit_data):
    """Update an existing custom habit"""
    conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
    cursor = conn.cursor()
    
    cursor.execute("""
        UPDATE custom_habits 
        SET name = ?, description = ?, emoji = ?, metaphor = ?, coins = ?, updated_at = CURRENT_TIMESTAMP
        WHERE habit_id = ?
    """, (
        habit_data['name'],
        habit_data.get('description', ''),
        habit_data.get('emoji', '⚽'),
        habit_data.get('metaphor', ''),
        habit_data.get('coins', 5),
        habit_id
    ))
    
    conn.commit()
    conn.close()

def delete_custom_habit(habit_id):
    """Delete a custom habit"""
    conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM custom_habits WHERE habit_id = ?", (habit_id,))
    
    conn.commit()
    conn.close()

def toggle_habit_active(habit_id, is_active):
    """Toggle habit active status"""
    conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
    cursor = conn.cursor()
    
    cursor.execute("""
        UPDATE custom_habits 
        SET is_active = ?, updated_at = CURRENT_TIMESTAMP
        WHERE habit_id = ?
    """, (is_active, habit_id))
    
    conn.commit()
    conn.close()

def reorder_habits(habit_orders):
    """Reorder custom habits"""
    conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
    cursor = conn.cursor()
    
    for habit_id, sort_order in habit_orders.items():
        cursor.execute("""
            UPDATE custom_habits 
            SET sort_order = ?, updated_at = CURRENT_TIMESTAMP
            WHERE habit_id = ?
        """, (sort_order, habit_id))
    
    conn.commit()
    conn.close()
