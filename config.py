"""
Configuration settings for GameDay Mindset app
"""

# App Configuration
APP_NAME = "Training Ground"
APP_ICON = "⚽"
APP_THEME = "light"

# Database Configuration
DATABASE_PATH = "training_ground.db"

# Coach Dembélé Configuration
COACH_NAME = "Coach Dembélé"
COACH_EMOJI = "👨‍🏫"

# Default Habit Configuration (Empty - only custom habits)
DEFAULT_HABITS = {}

# Badge Configuration (Soccer Theme)
BADGES = {
    'rookie': {
        'name': '⚽ Rookie Player',
        'description': 'Complete your first habit',
        'requirement': 'Complete 1 habit',
        'icon': '⚽',
        'coins': 25
    },
    'consistent': {
        'name': '🔥 Consistent Performer',
        'description': 'Complete habits for 7 days straight',
        'requirement': '7-day streak',
        'icon': '🔥',
        'coins': 25
    },
    'champion': {
        'name': '🏆 League Champion',
        'description': 'Complete habits for 30 days straight',
        'requirement': '30-day streak',
        'icon': '🏆',
        'coins': 25
    },
    'morning_master': {
        'name': '🌅 Early Bird',
        'description': 'Complete morning routine 10 times',
        'requirement': '10 morning routines',
        'icon': '🌅',
        'coins': 25
    },
    'mental_warrior': {
        'name': '🧠 Mental Strength',
        'description': 'Complete 20 pre-match checks',
        'requirement': '20 pre-match checks',
        'icon': '🧠',
        'coins': 25
    },
    'perfect_week': {
        'name': '⭐ Perfect Week',
        'description': 'Complete all habits every day for a week',
        'requirement': 'Perfect week',
        'icon': '⭐',
        'coins': 25
    },
    'golden_boot': {
        'name': '🥇 Golden Boot',
        'description': 'Complete morning routine before 8 AM',
        'requirement': 'Early morning routine',
        'icon': '🥇',
        'coins': 25
    },
    'streak_master': {
        'name': '⚡ Streak Master',
        'description': 'Maintain a 50-day streak',
        'requirement': '50-day streak',
        'icon': '⚡',
        'coins': 25
    },
    'clean_sheet': {
        'name': '🧤 Clean Sheet',
        'description': 'Complete all wellness habits in one day',
        'requirement': 'All wellness habits',
        'icon': '🧤',
        'coins': 25
    },
    'legend': {
        'name': '👑 Club Legend',
        'description': 'Complete 100 days of habits',
        'requirement': '100 days total',
        'icon': '👑',
        'coins': 25
    }
}

# Motivational Messages (Soccer Theme)
MOTIVATIONAL_MESSAGES = [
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

# Daily Tips (Soccer Theme)
DAILY_TIPS = [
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

# Daily Challenges (Soccer Theme)
DAILY_CHALLENGES = [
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
