# Project Description

## Short Project Description

My project is a Streamlit web app inspired by my larger "Coach Dembélé" football-themed mental wellness app. It lets users enter text about how they feel and then uses the OpenAI API to analyze the sentiment of that text (positive, neutral, or negative) and give a short motivational message in response.

The app has a simple user interface built with Streamlit. The user types a message in a text box, clicks Analyze Mood, and the app shows the sentiment result and an AI-generated pep talk. It connects to OpenAI securely using a secret API key saved in a local configuration file.

This project helped me learn how to connect a frontend (Streamlit UI) to an AI API, handle user input, and process results safely.

## Key Features

- **Simple Text Input**: Users can type freely about their feelings
- **Sentiment Analysis**: AI analyzes text and categorizes it as positive, neutral, or negative
- **Personalized Messages**: Coach Dembélé provides motivational pep talks based on sentiment
- **Secure API Integration**: Uses environment variables to safely store OpenAI API key
- **Session History**: Tracks mood analyses during the current session

## Technical Stack

- **Frontend**: Streamlit (Python web framework)
- **AI Service**: OpenAI API (GPT-3.5-turbo)
- **Language**: Python 3.10+
- **Security**: Environment variables for API keys

## How It Works

1. User enters text in the text area
2. User clicks "Analyze Mood" button
3. App sends text to OpenAI API for sentiment analysis
4. AI determines sentiment (positive/neutral/negative)
5. AI generates a personalized motivational message
6. Results are displayed to the user
7. Analysis is saved to session history

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Set OpenAI API key: `export OPENAI_API_KEY="your-key-here"` (or use `.env` file)
3. Run the app: `streamlit run app.py` or use `run.ps1`

## Learning Outcomes

- Connecting Streamlit frontend to external APIs
- Handling user input and form submissions
- Processing AI responses and displaying results
- Secure API key management
- Building interactive web applications




