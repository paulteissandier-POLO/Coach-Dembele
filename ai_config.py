"""
AI Configuration for Training Ground App
"""

import os

# OpenAI Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
OPENAI_MODEL = "gpt-3.5-turbo"
OPENAI_MAX_TOKENS = 150
OPENAI_TEMPERATURE = 0.7

# AI Features Configuration
AI_FEATURES = {
    'personalized_messages': True,
    'habit_suggestions': True,
    'pattern_analysis': True,
    'smart_notifications': True,
    'interactive_coaching': True
}

# Fallback to rule-based AI if OpenAI is not available
USE_RULE_BASED_FALLBACK = True

# Advanced Football AI Message Templates
AI_MESSAGE_TEMPLATES = {
    'high_mood': [
        "🏆 Coach Dembélé: 'You're playing like Barcelona 2009 - unstoppable! As Messi says: I always try to be better than I was yesterday.'",
        "⚡ Coach Dembélé: 'This is Real Madrid's La Décima energy! Like Ronaldo: I'm living a dream I never want to wake up from.'",
        "🌟 Coach Dembélé: 'Manchester City's 100-point season form! As Guardiola says: The ball is the most important thing.'"
    ],
    'low_mood': [
        "💪 Coach Dembélé: 'Every champion has their Istanbul 2005 moment. As Zidane said: You must fight to reach your dream.'",
        "⚽ Coach Dembélé: 'Time for Mourinho's defensive masterclass. The Special One says: The most important thing is not the system, but the players.'",
        "🔥 Coach Dembélé: 'Like Liverpool's comeback against Barcelona - champions rise from setbacks! As Klopp says: I want to see the fire in your eyes.'"
    ],
    'medium_mood': [
        "🎯 Coach Dembélé: 'Like Pep's tiki-taka - consistency in small habits creates beautiful results!'",
        "⚽ Coach Dembélé: 'Liverpool's 2018-19 building phase - you're creating something special! As Klopp says: Football is the most important of the least important things.'",
        "💎 Coach Dembélé: 'Every day you train, you're adding another piece to your masterpiece. Like Zidane: When you play with a smile, you play better.'"
    ],
    'long_streak': [
        "🔥 Coach Dembélé: 'Real Madrid's 2016-18 Champions League mode - unstoppable! As Ronaldo says: Your love makes me strong, your hate makes me unstoppable.'",
        "🏆 Coach Dembélé: 'Barcelona's 2009-11 consistency! This is what separated them from the rest. Like Messi: The ball and I are friends.'",
        "⚡ Coach Dembélé: 'Liverpool's 44-game unbeaten run energy! As Klopp says: The best moment to win the ball is immediately after your team just lost it.'"
    ],
    'no_streak': [
        "🎯 Coach Dembélé: 'Every champion started with day one - even Messi's first touch was just a touch! As Zidane said: You must fight to reach your dream.'",
        "⚽ Coach Dembélé: 'Today is your pre-season - time to build the foundation for greatness! Like Guardiola: I want to win, but I want to win in a certain way.'",
        "💪 Coach Dembélé: 'The Special One started somewhere - this is your Porto moment! As Mourinho says: I am a special one, but I am not the only one.'"
    ]
}

# Smart Notification Times
NOTIFICATION_TIMES = {
    'morning_motivation': {'start': 8, 'end': 10},
    'afternoon_check': {'start': 14, 'end': 16},
    'evening_wrap': {'start': 20, 'end': 22}
}

# Advanced Football Habit Suggestion Categories
HABIT_CATEGORIES = {
    'tactical_training': [
        {'name': '📊 Tactical Analysis', 'description': 'Study football tactics for 15 minutes (formations, strategies)', 'metaphor': 'Like Guardiola studying opponents - knowledge is power'},
        {'name': '🧠 Mental Training', 'description': 'Visualize your goals and success for 10 minutes', 'metaphor': 'Like Ronaldo\'s pre-match visualization routine'},
        {'name': '🎬 Film Study', 'description': 'Watch highlights of great matches or players', 'metaphor': 'Studying game footage like professional analysts'},
        {'name': '💪 Pressure Training', 'description': 'Do something challenging outside your comfort zone', 'metaphor': 'Training under pressure like penalty shootouts'}
    ],
    'physical_preparation': [
        {'name': '🏃‍♂️ Pre-Match Warm-up', 'description': 'Take a 10-minute walk or light jog', 'metaphor': 'Like a warm-up before the main training session'},
        {'name': '💧 Pre-Match Hydration', 'description': 'Drink a glass of water', 'metaphor': 'Fueling for the 90-minute match ahead'},
        {'name': '⚽ Skill Practice', 'description': 'Practice ball control or juggling for 15 minutes', 'metaphor': 'Like Messi\'s daily touch training - muscle memory'},
        {'name': '🛁 Recovery Session', 'description': 'Take a cold shower or ice bath for 3-5 minutes', 'metaphor': 'Professional recovery like after a 90-minute match'}
    ],
    'mental_conditioning': [
        {'name': '🧘‍♂️ Mental Reset', 'description': 'Take 5 minutes to center yourself and breathe', 'metaphor': 'Like a halftime team talk - reset and refocus'},
        {'name': '🙏 Post-Match Reflection', 'description': 'Write down 3 things you\'re grateful for today', 'metaphor': 'Post-match analysis and gratitude practice'},
        {'name': '🎵 Pump-up Music', 'description': 'Listen to your favorite motivational song', 'metaphor': 'Stadium atmosphere music for peak performance'},
        {'name': '🤝 Team Building', 'description': 'Connect with friends or family for 20 minutes', 'metaphor': 'Building team chemistry like a successful squad'}
    ],
    'championship_essentials': [
        {'name': '😴 Recovery Time', 'description': 'Get 7-8 hours of quality sleep', 'metaphor': 'Like Messi\'s recovery between matches - essential for peak performance'},
        {'name': '📚 Tactical Study', 'description': 'Read for 15 minutes', 'metaphor': 'Studying the game like Guardiola studies opponents'},
        {'name': '⚽ Training Session', 'description': 'Get your body moving for 20+ minutes', 'metaphor': 'Daily training like professional players'},
        {'name': '🥗 Nutrition Fuel', 'description': 'Eat a balanced meal with proper hydration', 'metaphor': 'Fueling like a professional athlete for peak performance'}
    ]
}




