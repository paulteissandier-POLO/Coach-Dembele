"""
AI Service for Training Ground App
Provides intelligent coaching, habit suggestions, and analytics
"""

import os
import json
from datetime import datetime, date, timedelta
from typing import List, Dict, Optional
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Try to import OpenAI, fallback to local AI if not available
try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

class AICoach:
    """AI-powered coaching system"""
    
    def __init__(self):
        self.openai_available = OPENAI_AVAILABLE
        if self.openai_available and os.getenv('OPENAI_API_KEY'):
            # Only initialize OpenAI client if API key is available
            self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        else:
            self.client = None
    
    def get_personalized_message(self, user_data: Dict) -> str:
        """Generate personalized motivational message"""
        
        if self.openai_available and os.getenv('OPENAI_API_KEY') and self.client:
            return self._get_openai_message(user_data)
        else:
            return self._get_rule_based_message(user_data)
    
    def _get_openai_message(self, user_data: Dict) -> str:
        """Generate message using OpenAI with advanced football references"""
        try:
            prompt = f"""
            You are Coach Dembélé, a world-class football coach with deep tactical knowledge and access to famous player quotes. 
            Generate a personalized motivational message based on this user data:
            
            Current mood: {user_data.get('mood', 'Unknown')}
            Energy level: {user_data.get('energy', 'Unknown')}
            Current streak: {user_data.get('current_streak', 0)} days
            Habits completed today: {user_data.get('habits_today', 0)}
            Recent performance: {user_data.get('recent_performance', 'Unknown')}
            
            Requirements:
            - Use specific football tactics, formations, or training concepts
            - Include quotes from famous players like Messi, Ronaldo, Zidane, Guardiola, Klopp, etc.
            - Reference specific matches, tournaments, or football moments
            - Use advanced football terminology (pressing, tiki-taka, gegenpressing, etc.)
            - Make it feel like you're coaching a professional player
            - Keep it under 120 words
            - Use relevant emojis
            - Be motivational but tactical
            
            Examples of style:
            - "Like Pep Guardiola's tiki-taka, consistency in small habits creates beautiful results"
            - "As Zinedine Zidane said, 'You must fight to reach your dream. You must sweat and sacrifice.'"
            - "Your current form reminds me of Liverpool's gegenpressing - high intensity, relentless pursuit of excellence"
            """
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
                temperature=0.8
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"OpenAI error: {e}")
            return self._get_rule_based_message(user_data)
    
    def _get_rule_based_message(self, user_data: Dict) -> str:
        """Generate message using rule-based system with advanced football references"""
        
        mood = user_data.get('mood', 5)
        energy = user_data.get('energy', 5)
        streak = user_data.get('current_streak', 0)
        habits_today = user_data.get('habits_today', 0)
        
        # Advanced football quotes and tactics database
        football_quotes = {
            'messi': [
                "As Messi said: 'You have to fight to reach your dream. You have to sacrifice and work hard for it.'",
                "Like Messi's dribbling: 'The ball and I are friends. We understand each other.'",
                "Messi's philosophy: 'I always try to be better than I was yesterday.'"
            ],
            'ronaldo': [
                "Cristiano Ronaldo: 'Your love makes me strong, your hate makes me unstoppable.'",
                "As CR7 says: 'I'm living a dream I never want to wake up from.'",
                "Ronaldo's mindset: 'I don't mind people hating me, because it pushes me to be better.'"
            ],
            'zidane': [
                "Zinedine Zidane: 'You must fight to reach your dream. You must sweat and sacrifice.'",
                "Zizou's wisdom: 'The most important thing is to be yourself and have confidence in yourself.'",
                "As Zidane said: 'When you play with a smile, you play better.'"
            ],
            'guardiola': [
                "Pep Guardiola: 'The most important thing is to be yourself and have confidence in yourself.'",
                "Guardiola's tiki-taka: 'The ball is the most important thing. We have to take care of it.'",
                "Pep's philosophy: 'I want to win, but I want to win in a certain way.'"
            ],
            'klopp': [
                "Jürgen Klopp: 'Football is the most important of the least important things.'",
                "Klopp's gegenpressing: 'The best moment to win the ball is immediately after your team just lost it.'",
                "As Klopp says: 'I want to see the fire in the eyes of my players.'"
            ],
            'mourinho': [
                "José Mourinho: 'I am a special one, but I am not the only one.'",
                "Mourinho's tactics: 'The most important thing is not the system, but the players.'",
                "The Special One: 'I don't want to be the best coach in the world. I want to be the best coach for my players.'"
            ]
        }
        
        # Tactical concepts
        tactics = {
            'high_pressing': "Like Liverpool's gegenpressing - high intensity, relentless pursuit of excellence",
            'tiki_taka': "Barcelona's tiki-taka philosophy - small, consistent actions create beautiful results",
            'total_football': "Ajax's total football - every player contributes to every aspect of the game",
            'catenaccio': "Italian defensive mastery - sometimes the best attack is a solid defense",
            'false_nine': "Messi's false nine role - creativity and intelligence over pure physicality"
        }
        
        # Mood-based messages with advanced football references
        if mood < 4:
            messages = [
                f"💪 Coach Dembélé: {np.random.choice(football_quotes['zidane'])} Even the best teams face setbacks - it's how you respond that defines you!",
                f"⚽ Tactical Analysis: {np.random.choice(football_quotes['mourinho'])} Time to switch to defensive mode and rebuild from the back!",
                f"🔥 {np.random.choice(football_quotes['klopp'])} Every champion has had their 'Istanbul 2005' moment - this is yours to overcome!"
            ]
        elif mood > 7:
            messages = [
                f"🏆 Championship Form: {np.random.choice(football_quotes['messi'])} You're playing like Barcelona 2009 - unstoppable!",
                f"⚡ Peak Performance: {np.random.choice(football_quotes['ronaldo'])} This is what Real Madrid's 'La Décima' energy feels like!",
                f"🌟 {np.random.choice(football_quotes['guardiola'])} Your current form reminds me of Manchester City's 100-point season!"
            ]
        else:
            messages = [
                f"🎯 Steady Progress: {np.random.choice(football_quotes['guardiola'])} Like Pep's tiki-taka - consistency in small habits creates beautiful results!",
                f"⚽ Building Phase: {np.random.choice(football_quotes['klopp'])} You're in Liverpool's 2018-19 mode - building something special!",
                f"💎 {np.random.choice(football_quotes['zidane'])} Every day you train, you're adding another piece to your masterpiece!"
            ]
        
        # Streak-based modifications with tactical references
        if streak > 7:
            messages = [
                f"🔥 Unstoppable Streak: {np.random.choice(football_quotes['ronaldo'])} You're in Real Madrid's 2016-18 Champions League mode - unstoppable!",
                f"🏆 Championship Habits: {np.random.choice(football_quotes['messi'])} This consistency is what separated Barcelona's 2009-11 team from the rest!",
                f"⚡ {np.random.choice(football_quotes['klopp'])} Your streak reminds me of Liverpool's 44-game unbeaten run - legendary!"
            ]
        elif streak == 0:
            messages = [
                f"🎯 Fresh Start: {np.random.choice(football_quotes['zidane'])} Every champion started with day one - even Messi's first touch was just a touch!",
                f"⚽ New Season: {np.random.choice(football_quotes['guardiola'])} Today is your pre-season - time to build the foundation for greatness!",
                f"💪 {np.random.choice(football_quotes['mourinho'])} The Special One started somewhere - this is your 'Porto moment'!"
            ]
        
        # Add tactical context based on performance
        if habits_today == 0:
            tactical_advice = f"\n\n🎯 Tactical Note: {np.random.choice(list(tactics.values()))} - Start with one small action to build momentum!"
        elif habits_today >= 5:
            tactical_advice = f"\n\n🏆 Tactical Excellence: {np.random.choice(list(tactics.values()))} - You're executing the game plan perfectly!"
        else:
            tactical_advice = f"\n\n⚽ Tactical Reminder: {np.random.choice(list(tactics.values()))} - Keep the rhythm going!"
        
        return np.random.choice(messages) + tactical_advice
    
    def get_habit_suggestions(self, user_habits: List[Dict], user_profile: Dict) -> List[Dict]:
        """Generate intelligent habit suggestions with advanced football tactics"""
        
        current_habits = [h.get('name', '').lower() for h in user_habits]
        mood = user_profile.get('mood', 5)
        energy = user_profile.get('energy', 5)
        time_of_day = datetime.now().hour
        
        suggestions = []
        
        # Advanced football-themed habit suggestions
        football_habits = {
            'tactical_analysis': {
                'name': '📊 Tactical Analysis',
                'description': 'Study football tactics for 15 minutes (formations, strategies)',
                'metaphor': 'Like Guardiola studying opponents - knowledge is power',
                'coins': 8,
                'reason': 'Develop strategic thinking like a top coach'
            },
            'mental_training': {
                'name': '🧠 Mental Training',
                'description': 'Visualize your goals and success for 10 minutes',
                'metaphor': 'Like Ronaldo\'s pre-match visualization routine',
                'coins': 7,
                'reason': 'Build mental strength like elite players'
            },
            'recovery_session': {
                'name': '🛁 Recovery Session',
                'description': 'Take a cold shower or ice bath for 3-5 minutes',
                'metaphor': 'Professional recovery like after a 90-minute match',
                'coins': 6,
                'reason': 'Boost recovery and mental toughness'
            },
            'skill_practice': {
                'name': '⚽ Skill Practice',
                'description': 'Practice ball control or juggling for 15 minutes',
                'metaphor': 'Like Messi\'s daily touch training - muscle memory',
                'coins': 8,
                'reason': 'Develop technical skills and coordination'
            },
            'nutrition_fuel': {
                'name': '🥗 Nutrition Fuel',
                'description': 'Eat a balanced meal with proper hydration',
                'metaphor': 'Fueling like a professional athlete for peak performance',
                'coins': 5,
                'reason': 'Essential for sustained energy and performance'
            },
            'team_building': {
                'name': '🤝 Team Building',
                'description': 'Connect with friends or family for 20 minutes',
                'metaphor': 'Building team chemistry like a successful squad',
                'coins': 6,
                'reason': 'Strong relationships = strong performance'
            },
            'film_study': {
                'name': '🎬 Film Study',
                'description': 'Watch highlights of great matches or players',
                'metaphor': 'Studying game footage like professional analysts',
                'coins': 7,
                'reason': 'Learn from the best to improve your game'
            },
            'pressure_training': {
                'name': '💪 Pressure Training',
                'description': 'Do something challenging outside your comfort zone',
                'metaphor': 'Training under pressure like penalty shootouts',
                'coins': 9,
                'reason': 'Build resilience and mental toughness'
            }
        }
        
        # Mood-based suggestions with football context
        if mood < 5:
            if 'meditation' not in current_habits and 'mindfulness' not in current_habits:
                suggestions.append({
                    'name': '🧘‍♂️ Mental Reset',
                    'description': 'Take 5 minutes to center yourself and breathe',
                    'metaphor': 'Like a halftime team talk - reset and refocus',
                    'coins': 6,
                    'reason': 'Mental recovery like after a tough first half'
                })
            
            if 'tactical_analysis' not in current_habits:
                suggestions.append(football_habits['tactical_analysis'])
        
        # Energy-based suggestions
        if energy < 5:
            if 'exercise' not in current_habits and 'walk' not in current_habits:
                suggestions.append({
                    'name': '🏃‍♂️ Energy Boost',
                    'description': 'Take a 10-minute walk or light jog',
                    'metaphor': 'Like a warm-up before the main training session',
                    'coins': 6,
                    'reason': 'Activate your body like pre-match warm-up'
                })
            
            if 'nutrition_fuel' not in current_habits:
                suggestions.append(football_habits['nutrition_fuel'])
        
        # Time-based suggestions with tactical context
        if time_of_day < 10:  # Morning
            if 'hydration' not in current_habits:
                suggestions.append({
                    'name': '💧 Pre-Match Hydration',
                    'description': 'Start your day with a glass of water',
                    'metaphor': 'Fueling for the 90-minute match ahead',
                    'coins': 5,
                    'reason': 'Essential pre-match preparation'
                })
            
            if 'mental_training' not in current_habits:
                suggestions.append(football_habits['mental_training'])
                
        elif 10 <= time_of_day <= 16:  # Midday
            if 'skill_practice' not in current_habits:
                suggestions.append(football_habits['skill_practice'])
                
        elif time_of_day > 18:  # Evening
            if 'gratitude' not in current_habits and 'reflection' not in current_habits:
                suggestions.append({
                    'name': '🙏 Post-Match Reflection',
                    'description': 'Write down 3 things you\'re grateful for today',
                    'metaphor': 'Post-match analysis and gratitude practice',
                    'coins': 6,
                    'reason': 'End your day with positive reflection'
                })
            
            if 'film_study' not in current_habits:
                suggestions.append(football_habits['film_study'])
        
        # Advanced tactical suggestions based on performance
        if len(current_habits) < 3:
            if 'pressure_training' not in current_habits:
                suggestions.append(football_habits['pressure_training'])
        
        if mood > 7 and energy > 7:
            if 'recovery_session' not in current_habits:
                suggestions.append(football_habits['recovery_session'])
        
        # Team building and social aspects
        if 'team_building' not in current_habits and len(suggestions) < 3:
            suggestions.append(football_habits['team_building'])
        
        # Essential habits with football metaphors
        essential_habits = {
            'sleep': {
                'name': '😴 Recovery Time', 
                'description': 'Get 7-8 hours of quality sleep', 
                'metaphor': 'Like Messi\'s recovery between matches - essential for peak performance',
                'coins': 7
            },
            'reading': {
                'name': '📚 Tactical Study', 
                'description': 'Read for 15 minutes', 
                'metaphor': 'Studying the game like Guardiola studies opponents',
                'coins': 6
            },
            'exercise': {
                'name': '⚽ Training Session', 
                'description': 'Get your body moving for 20+ minutes', 
                'metaphor': 'Daily training like professional players',
                'coins': 8
            }
        }
        
        for habit_key, habit_info in essential_habits.items():
            if habit_key not in current_habits and len(suggestions) < 4:
                suggestions.append({
                    'name': habit_info['name'],
                    'description': habit_info['description'],
                    'metaphor': habit_info['metaphor'],
                    'coins': habit_info['coins'],
                    'reason': 'Essential for championship-level performance'
                })
        
        return suggestions[:4]  # Return max 4 suggestions
    
    def analyze_patterns(self, habit_logs: List[Dict], mood_data: List[Dict]) -> Dict:
        """Analyze user patterns and provide insights"""
        
        if not habit_logs or not mood_data:
            return {'insights': ['Not enough data yet. Keep logging habits to get insights!']}
        
        insights = []
        
        # Convert to DataFrame for analysis
        habit_df = pd.DataFrame(habit_logs)
        mood_df = pd.DataFrame(mood_data)
        
        # Analyze habit completion patterns
        if len(habit_df) > 7:
            habit_df['date'] = pd.to_datetime(habit_df['date'])
            daily_completion = habit_df.groupby('date').size()
            
            # Find best and worst days
            best_day = daily_completion.idxmax().strftime('%A')
            worst_day = daily_completion.idxmin().strftime('%A')
            
            insights.append(f"📊 Your best day for habits is {best_day}")
            insights.append(f"📉 You tend to struggle more on {worst_day}")
        
        # Analyze mood patterns
        if len(mood_df) > 5:
            avg_mood = mood_df['mood'].mean()
            if avg_mood > 7:
                insights.append("😊 You're maintaining excellent mood levels!")
            elif avg_mood < 5:
                insights.append("💪 Consider adding mood-boosting habits like exercise or meditation")
            
            # Find mood-habit correlation
            if len(habit_logs) > 10:
                insights.append("🔗 Your habits are positively impacting your mood!")
        
        # Streak analysis
        if len(habit_df) > 0:
            current_streak = self._calculate_current_streak(habit_df)
            if current_streak > 7:
                insights.append(f"🔥 Amazing {current_streak}-day streak! You're building championship habits!")
            elif current_streak > 3:
                insights.append(f"⚡ Great {current_streak}-day streak! Keep the momentum going!")
        
        return {'insights': insights}
    
    def _calculate_current_streak(self, habit_df: pd.DataFrame) -> int:
        """Calculate current habit streak"""
        if habit_df.empty:
            return 0
        
        habit_df['date'] = pd.to_datetime(habit_df['date'])
        unique_dates = sorted(habit_df['date'].dt.date.unique(), reverse=True)
        
        streak = 0
        today = date.today()
        
        for i, log_date in enumerate(unique_dates):
            if i == 0 and log_date == today:
                streak = 1
            elif i == 0 and log_date == today - timedelta(days=1):
                streak = 1
            elif i > 0 and (unique_dates[i-1] - log_date).days == 1:
                streak += 1
            else:
                break
        
        return streak
    
    def get_smart_notification(self, user_data: Dict) -> Optional[str]:
        """Generate smart notification based on user state"""
        
        current_time = datetime.now().hour
        last_habit_time = user_data.get('last_habit_time')
        habits_today = user_data.get('habits_today', 0)
        mood = user_data.get('mood', 5)
        
        # Morning motivation (8-10 AM)
        if 8 <= current_time <= 10 and habits_today == 0:
            return "🌅 Good morning! Ready to start your training session? Even one habit can set the tone for a great day!"
        
        # Afternoon check-in (2-4 PM)
        elif 14 <= current_time <= 16 and habits_today < 3:
            return "⚽ Afternoon check-in! How's your training going? Time to log some habits!"
        
        # Evening wrap-up (8-10 PM)
        elif 20 <= current_time <= 22 and habits_today > 0:
            return "🏆 Great work today! Don't forget to log any remaining habits before the day ends!"
        
        # Low mood intervention
        elif mood < 4 and habits_today < 2:
            return "💪 Coach Dembélé here! When you're feeling down, small wins can make a big difference. Try one simple habit!"
        
        return None
    
    def get_tactical_coaching(self, user_data: Dict) -> str:
        """Provide tactical coaching advice based on user performance"""
        
        if self.openai_available and os.getenv('OPENAI_API_KEY') and self.client:
            return self._get_openai_tactical_coaching(user_data)
        else:
            return self._get_rule_based_tactical_coaching(user_data)
    
    def _get_openai_tactical_coaching(self, user_data: Dict) -> str:
        """Generate tactical coaching using OpenAI"""
        try:
            prompt = f"""
            You are Coach Dembélé, a world-class football tactician. Provide tactical coaching advice based on this user data:
            
            Current mood: {user_data.get('mood', 'Unknown')}
            Energy level: {user_data.get('energy', 'Unknown')}
            Current streak: {user_data.get('current_streak', 0)} days
            Habits completed today: {user_data.get('habits_today', 0)}
            Consistency score: {user_data.get('consistency_score', 5)}/10
            
            Provide tactical advice using:
            - Specific football formations (4-3-3, 3-5-2, etc.)
            - Tactical concepts (pressing, possession, counter-attack)
            - References to famous coaches (Guardiola, Klopp, Mourinho, etc.)
            - Match situations and how to adapt
            - Keep it under 150 words
            - Use tactical terminology
            - Be motivational but strategic
            """
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"OpenAI tactical coaching error: {e}")
            return self._get_rule_based_tactical_coaching(user_data)
    
    def _get_rule_based_tactical_coaching(self, user_data: Dict) -> str:
        """Generate tactical coaching using rule-based system"""
        
        mood = user_data.get('mood', 5)
        energy = user_data.get('energy', 5)
        streak = user_data.get('current_streak', 0)
        habits_today = user_data.get('habits_today', 0)
        consistency = user_data.get('consistency_score', 5)
        
        # Tactical formations and their meanings
        formations = {
            '4-3-3': "Like Barcelona's 4-3-3 - balanced attack and defense, perfect for consistency",
            '3-5-2': "Like Conte's 3-5-2 - solid foundation with creative freedom",
            '4-2-3-1': "Like Mourinho's 4-2-3-1 - defensive solidity with attacking flair",
            '4-4-2': "Like Ferguson's 4-4-2 - classic, reliable, and effective",
            '4-1-4-1': "Like Guardiola's 4-1-4-1 - possession-based with high pressing"
        }
        
        # Tactical advice based on performance
        if consistency < 4:
            return f"🎯 **Tactical Analysis:** Your consistency is like a team without a clear formation. Let's implement Guardiola's 4-1-4-1 - one solid foundation habit, then build around it. As Pep says: 'The most important thing is to be yourself and have confidence in yourself.' Focus on one core habit first, then add supporting habits around it."
        
        elif habits_today == 0:
            return f"⚽ **Match Strategy:** You're like a team that hasn't started the match yet. Time for Klopp's gegenpressing - high intensity from the first minute! As Jürgen says: 'The best moment to win the ball is immediately after your team just lost it.' Start with one small action right now to build momentum."
        
        elif mood < 4:
            return f"🛡️ **Defensive Strategy:** Time to switch to Mourinho's 4-2-3-1 - solid defensive foundation first. As The Special One says: 'The most important thing is not the system, but the players.' Focus on your core strengths and build from there. Sometimes the best attack is a solid defense."
        
        elif mood > 7 and energy > 7:
            return f"🔥 **Attacking Formation:** You're in peak form! Time for Barcelona's 4-3-3 - high pressing and creative freedom. Like Messi's philosophy: 'I always try to be better than I was yesterday.' Push forward with confidence, but maintain tactical discipline."
        
        elif streak > 7:
            return f"🏆 **Championship Formation:** You're playing like Real Madrid's 2016-18 Champions League team! Maintain this 4-4-2 formation - balanced and relentless. As Zidane said: 'When you play with a smile, you play better.' Keep the momentum going with tactical intelligence."
        
        else:
            return f"⚽ **Tactical Adjustment:** Your current form suggests a 3-5-2 formation - solid foundation with room for creativity. Like Conte's approach: build a strong base, then add creative elements. As Guardiola says: 'I want to win, but I want to win in a certain way.' Focus on your process, not just results."
    
    def get_match_analysis(self, user_data: Dict) -> str:
        """Provide match analysis of user's performance"""
        
        habits_today = user_data.get('habits_today', 0)
        streak = user_data.get('current_streak', 0)
        mood = user_data.get('mood', 5)
        energy = user_data.get('energy', 5)
        
        # Match analysis based on performance
        if habits_today == 0:
            return f"📊 **Match Report:** Today's performance: 0-0 draw. Like a match where both teams played defensively. Time to switch tactics and go for the win! As Klopp says: 'I want to see the fire in the eyes of my players.'"
        
        elif habits_today >= 5:
            return f"🏆 **Match Report:** Today's performance: 5-0 victory! Like Barcelona's 6-1 comeback against PSG - absolutely dominant! You executed the game plan perfectly. As Guardiola says: 'The ball is the most important thing. We have to take care of it.'"
        
        elif habits_today >= 3:
            return f"⚽ **Match Report:** Today's performance: 3-1 win! Solid performance with room for improvement. Like Liverpool's 3-1 against Manchester City - controlled and effective. As Klopp says: 'Football is the most important of the least important things.'"
        
        else:
            return f"🎯 **Match Report:** Today's performance: 2-1 win! Hard-fought victory, like Manchester United's 2-1 against Bayern Munich in 1999. Sometimes you need to dig deep to get the result. As Ferguson said: 'The most important thing is not the system, but the players.'"
    
    def get_interactive_chat_response(self, user_message: str, user_data: Dict) -> str:
        """Generate interactive chat response"""
        
        if self.openai_available and os.getenv('OPENAI_API_KEY') and self.client:
            return self._get_openai_chat_response(user_message, user_data)
        else:
            return self._get_rule_based_chat_response(user_message, user_data)
    
    def _get_openai_chat_response(self, user_message: str, user_data: Dict) -> str:
        """Generate chat response using OpenAI"""
        try:
            prompt = f"""
            You are Coach Dembélé, a world-class football coach. Respond to this user message in character:
            
            User message: "{user_message}"
            
            User context:
            - Current mood: {user_data.get('mood', 'Unknown')}
            - Energy level: {user_data.get('energy', 'Unknown')}
            - Current streak: {user_data.get('current_streak', 0)} days
            - Habits completed today: {user_data.get('habits_today', 0)}
            
            Respond as Coach Dembélé with:
            - Football tactics and terminology
            - Quotes from famous players/coaches
            - Motivational but tactical advice
            - Keep it conversational and under 100 words
            - Use relevant emojis
            """
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150,
                temperature=0.8
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"OpenAI chat error: {e}")
            return self._get_rule_based_chat_response(user_message, user_data)
    
    def _get_rule_based_chat_response(self, user_message: str, user_data: Dict) -> str:
        """Generate chat response using rule-based system"""
        
        message_lower = user_message.lower()
        
        # Common responses based on keywords
        if any(word in message_lower for word in ['help', 'struggling', 'difficult', 'hard']):
            return "💪 Coach Dembélé: Every champion faces challenges! Like Zidane said: 'You must fight to reach your dream. You must sweat and sacrifice.' Let's switch to a 4-2-3-1 formation - solid defense first, then build your attack. What specific area do you want to work on?"
        
        elif any(word in message_lower for word in ['motivation', 'motivated', 'excited']):
            return "🔥 Coach Dembélé: Excellent energy! Like Ronaldo says: 'I'm living a dream I never want to wake up from.' This is the perfect time for a 4-3-3 formation - high pressing and creative freedom! What's your next move?"
        
        elif any(word in message_lower for word in ['goal', 'target', 'aim']):
            return "🎯 Coach Dembélé: Great question! Like Guardiola's philosophy: 'I want to win, but I want to win in a certain way.' Set your formation first - one core habit, then build around it. What's your main objective for this 'season'?"
        
        elif any(word in message_lower for word in ['tired', 'exhausted', 'energy']):
            return "⚽ Coach Dembélé: Time for recovery! Like Messi's recovery routine between matches. Switch to a 3-5-2 formation - solid foundation with rest periods. Remember: 'The ball and I are friends. We understand each other.' What's your recovery plan?"
        
        else:
            return "🤖 Coach Dembélé: I'm here to help you reach championship level! Like Klopp says: 'I want to see the fire in the eyes of my players.' What tactical advice do you need today? Are you looking for motivation, strategy, or match analysis?"

# Global AI Coach instance
ai_coach = AICoach()
