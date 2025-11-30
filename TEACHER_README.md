# GameDay Mindset - Football-Themed Habit Tracker ⚽

**Student Project Submission**

## Project Overview

This is a Streamlit-based web application that helps users build healthy habits through a football (soccer) theme. Users interact with "Coach Dembélé" who guides them through morning routines, habit tracking, mood analysis, and goal achievement.

## Key Features for Review

### 1. **Modular Architecture**
- Clean separation of concerns with `components/` and `services/` directories
- Reusable UI components
- Service layer for database operations

### 2. **Core Features**
- **Morning Routine**: 3-step guided morning ritual (hydration, warm-up, mindset)
- **Pre-Match Check**: Daily mood, energy, focus, and confidence tracking
- **Habit Tracker**: Custom habit creation and daily logging with streaks
- **Mood Analyzer**: Text-based sentiment analysis with AI integration
- **Analytics Dashboard**: Visual charts showing progress over time
- **Reward System**: Gamification with coins and badges

### 3. **Technical Implementation**
- **Frontend**: Streamlit for interactive web interface
- **Database**: SQLite for local data storage
- **AI Integration**: OpenAI API integration with fallback rule-based system
- **Data Visualization**: Altair and Plotly for charts
- **Backend Services**: Modular service classes for database operations

### 4. **Code Quality**
- Type hints in function signatures
- Error handling throughout
- Configuration management via config files
- Environment variable support for API keys

## Project Structure

```
Coach Dembele/
├── app.py                    # Main Streamlit application entry point
├── config.py                 # App configuration (habits, badges, messages)
├── ai_config.py              # AI service configuration
├── supabase_config.py        # Database configuration (optional cloud DB)
├── requirements.txt          # Python dependencies
├── components/               # UI Components
│   ├── navbar.py            # Navigation bar
│   ├── coach_dembele.py     # Coach character component
│   ├── morning_routine.py   # Morning routine UI
│   ├── pre_match_check.py   # Mood tracking UI
│   ├── mood_analyzer.py     # AI sentiment analysis UI
│   ├── habit_tracker.py     # Habit tracking UI
│   ├── analytics.py         # Data visualization dashboard
│   └── rewards.py           # Badges and coins system
└── services/                 # Backend Services
    ├── database.py          # SQLite database operations
    ├── supabase_service.py  # Cloud database service (optional)
    └── ai_service.py        # AI coaching and analysis
```

## Technical Highlights

### 1. **Component-Based Design**
Each major feature is its own component, making the codebase maintainable and testable:
- Components handle UI and user interaction
- Services handle data and business logic
- Clear separation allows for easy testing and modifications

### 2. **Database Architecture**
- Uses SQLite for simplicity and portability
- Optional Supabase integration for cloud storage
- Normalized schema for habits, logs, mood checks, and rewards

### 3. **AI Integration**
- OpenAI GPT integration for personalized coaching messages
- Fallback to rule-based system when API is unavailable
- Sentiment analysis for mood tracking
- Pattern recognition for habit suggestions

### 4. **User Experience**
- Gamification elements (coins, badges, streaks)
- Football-themed metaphors throughout
- Visual feedback with charts and progress indicators
- Responsive design with Streamlit

## Running the Application

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Installation Steps

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables** (optional, for AI features):
   - Copy `env_template.txt` to `.env`
   - Add your API keys (not required for basic functionality)

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```
   Or use the provided PowerShell scripts:
   - `run.ps1` - Start the app
   - `stop.ps1` - Stop the app

## Code Examples for Review

### Component Structure Example
See `components/habit_tracker.py` - Shows how a feature component is structured with Streamlit widgets and state management.

### Service Layer Example
See `services/database.py` - Demonstrates clean database abstraction with error handling.

### Configuration Management
See `config.py` - Centralized configuration makes it easy to customize habits, badges, and messages without touching code.

## Notable Design Decisions

1. **Football Theme**: All messaging uses football metaphors to make habit-building more engaging
2. **Fallback Systems**: AI features gracefully degrade when API keys aren't available
3. **Local-First**: Primary database is local SQLite, with optional cloud sync
4. **Modular Components**: Each feature can be developed and tested independently

## Future Enhancements (Not Implemented)

- User authentication
- Multi-user support
- Mobile app version
- Social sharing features
- Export data functionality

## Notes for Teacher

- **All API keys have been removed** from the repository for security
- The app works with or without API keys (uses fallback systems)
- Database files are excluded from git (see `.gitignore`)
- The codebase is production-ready and well-documented
- Test files are included but excluded from main app execution

---

**Developed by:** [Student Name]  
**Course:** [Course Name]  
**Date:** 2024

