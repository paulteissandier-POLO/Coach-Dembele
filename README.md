# Training Ground ⚽

A soccer-themed morning motivator and discipline coach app built with Streamlit. Meet Coach Dembélé, your personal training companion for building healthy habits and maintaining a winning mindset!

## Features

- **🌅 Pre-Match Warm-up**: 3-step guided plan (Hydration Drill, Warm-up Breath/Stretch, Mindset/Gratitude)
- **⚡ Pre-Match Check**: Track your mood, energy, focus, and calmness levels
- **💭 Mood Analyzer**: Enter text about how you feel and get AI-powered sentiment analysis with personalized motivational messages
- **📊 Training Ground**: Soccer-themed habit tracking with matches, fixtures, and seasons
- **📈 Analytics Dashboard**: Player stats radar, streak heatmaps, and trend analysis
- **🏆 Reward System**: Earn badges and coins for consistency
- **👨‍🏫 Coach Dembélé**: Your friendly soccer coach mascot and motivator
- **⚙️ Custom Habits**: Add, edit, and manage your own personalized habits

## Quick Start

### Option 1: Using the run script (Recommended)
```bash
python run_app.py
```

### Option 2: Direct Streamlit command
```bash
streamlit run app.py
```

## Installation

1. **Clone or download** the project files
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the app**:
   ```bash
   python run_app.py
   ```

## Usage Guide

### Getting Started
1. **Launch the app** - The app will open in your web browser
2. **Meet Coach Dembélé** - Your personal trainer appears in the sidebar
3. **Start with Morning Routine** - Begin your day with the 3-step plan
4. **Track your habits** - Log your daily activities throughout the day
5. **Check your progress** - View analytics and earn rewards

### Daily Workflow
1. **🌅 Pre-Match Warm-up**: Complete hydration, warm-up, and mindset exercises
2. **⚡ Pre-Match Check**: Rate your mood, energy, focus, and calmness
3. **📊 Training Ground**: Log your daily habits as you complete them
4. **📈 Review Progress**: Check your analytics and celebrate achievements
5. **🏆 Earn Rewards**: Collect coins and unlock badges for consistency
6. **⚙️ Manage Habits**: Add, edit, and customize your personal habits

### Features Explained

#### Pre-Match Warm-up (3 Steps)
- **💧 Hydration Drill**: Start with proper hydration
- **🧘‍♂️ Warm-up Breath & Stretch**: Prepare your mind and body
- **🧠 Mindset & Gratitude**: Set goals and practice gratitude

#### Pre-Match Check
- Rate your mental state on a 1-10 scale
- Track mood, energy, focus, and calmness
- Add notes about what's going well and challenges
- View trends over time

#### Mood Analyzer
- **Simple text input**: Type how you're feeling in natural language
- **AI sentiment analysis**: Get instant analysis (positive, neutral, or negative)
- **Personalized pep talks**: Receive motivational messages from Coach Dembélé
- **Mood history**: View your previous analyses in your session
- **OpenAI integration**: Uses OpenAI API for intelligent sentiment analysis

#### Training Ground (Habit Tracking)
- Default soccer-themed habits with football metaphors
- **Custom habits**: Add your own habits with names, emojis, and descriptions
- **Edit & manage**: Modify, activate/deactivate, and reorder habits
- Track streaks and consistency
- Weekly heatmaps and progress charts
- Earn coins for each completed habit

#### Analytics Dashboard
- Radar charts for mental state analysis
- Trend lines for habit completion
- Weekly activity heatmaps
- Correlation analysis between habits and mood

#### Rewards System
- **💰 Coins**: Earn 5 coins per habit, bonuses for streaks
- **🏅 Badges**: Unlock 10 different soccer-themed achievement badges
- **📊 Progress Tracking**: Visual progress bars for milestones
- **🎯 Daily Challenges**: Special tasks for bonus rewards

## Tech Stack

- **Frontend**: Streamlit (latest)
- **Database**: SQLite (local storage)
- **Charts**: Altair & Plotly
- **Language**: Python 3.10+
- **Architecture**: Modular components and services

## Project Structure

```
Training Ground/
├── app.py                 # Main Streamlit application
├── run_app.py            # Easy startup script
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── components/          # UI components
│   ├── navbar.py        # Navigation bar
│   ├── coach_dembele.py # Coach mascot
│   ├── morning_routine.py # Pre-match warm-up component
│   ├── pre_match_check.py # Pre-match check component
│   ├── mood_analyzer.py # Mood analyzer with sentiment analysis
│   ├── habit_tracker.py # Training ground component
│   ├── analytics.py     # Analytics dashboard
│   └── rewards.py       # Rewards and badges
└── services/            # Backend services
    └── database.py      # Database operations
```

## Data Privacy

- **Local Storage**: All data is stored locally in SQLite database
- **No Cloud**: No data is sent to external servers
- **Private**: Your habits and progress remain on your device

## Customization

The app is designed to be easily customizable:

- **Habits**: Modify `config.py` to add/remove habits
- **Badges**: Add new badges in the configuration
- **Messages**: Customize motivational messages and tips
- **Styling**: Update CSS in `app.py` for different themes

## Troubleshooting

### Common Issues

1. **App won't start**: Make sure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **Database errors**: Delete `gameday.db` to reset the database

3. **Port already in use**: Streamlit will automatically find an available port

### Getting Help

- Check the console output for error messages
- Ensure you're using Python 3.10 or higher
- Make sure all required packages are installed

## Contributing

This is a personal project, but feel free to:
- Report bugs or issues
- Suggest new features
- Fork and modify for your own use

## License

This project is for personal use. Feel free to modify and use it for your own habit tracking needs.

---

**Ready to become a champion? Start your Training Ground journey today! ⚽👨‍🏫**
