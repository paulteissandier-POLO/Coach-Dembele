"""
Mood Analyzer Component
Simple text-based sentiment analysis using OpenAI API
"""

import streamlit as st
import os

# Try to import OpenAI
try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

def analyze_sentiment_with_openai(text: str) -> tuple:
    """
    Analyze sentiment using OpenAI API
    Returns: (sentiment, message) where sentiment is 'positive', 'neutral', or 'negative'
    """
    if not OPENAI_AVAILABLE:
        return None, "OpenAI library not installed. Please install it with: pip install openai"
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        return None, "OpenAI API key not found. Please set the OPENAI_API_KEY environment variable."
    
    try:
        client = openai.OpenAI(api_key=api_key)
        
        # First, analyze sentiment
        sentiment_prompt = f"""
        Analyze the sentiment of the following text. Respond with ONLY one word: "positive", "neutral", or "negative".
        
        Text: "{text}"
        """
        
        sentiment_response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": sentiment_prompt}],
            max_tokens=10,
            temperature=0.3
        )
        
        sentiment = sentiment_response.choices[0].message.content.strip().lower()
        
        # Normalize sentiment to one of three values
        if "positive" in sentiment:
            sentiment = "positive"
        elif "negative" in sentiment:
            sentiment = "negative"
        else:
            sentiment = "neutral"
        
        # Generate motivational message based on sentiment
        message_prompt = f"""
        You are Coach Dembélé, a friendly football coach. The user wrote: "{text}"
        Their sentiment is: {sentiment}
        
        Provide a short, encouraging, and motivational message (2-3 sentences max) in a football-themed style.
        Be supportive and uplifting. Use football metaphors if appropriate.
        """
        
        message_response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": message_prompt}],
            max_tokens=150,
            temperature=0.7
        )
        
        message = message_response.choices[0].message.content.strip()
        
        return sentiment, message
        
    except Exception as e:
        return None, f"Error analyzing sentiment: {str(e)}"

def get_fallback_message(sentiment: str) -> str:
    """Get a fallback motivational message if OpenAI is not available"""
    messages = {
        "positive": "🏆 Coach Dembélé: Great to hear you're feeling positive! Like Messi says: 'I always try to be better than I was yesterday.' Keep that winning energy going!",
        "neutral": "⚽ Coach Dembélé: Sometimes steady is good! Like Guardiola's tiki-taka - consistency in small habits creates beautiful results. Keep moving forward!",
        "negative": "💪 Coach Dembélé: Every champion faces tough moments. As Zidane said: 'You must fight to reach your dream. You must sweat and sacrifice.' This is your comeback moment - you've got this!"
    }
    return messages.get(sentiment, messages["neutral"])

def show_mood_analyzer():
    """Display the mood analyzer interface"""
    
    st.markdown("# 💭 Mood Analyzer")
    st.markdown("### Share how you're feeling, and get a personalized pep talk from Coach Dembélé!")
    
    # Check OpenAI availability
    api_key = os.getenv('OPENAI_API_KEY')
    if not OPENAI_AVAILABLE:
        st.warning("⚠️ OpenAI library not installed. Install it with: `pip install openai`")
    elif not api_key:
        st.warning("⚠️ OpenAI API key not found. Set it as an environment variable: `OPENAI_API_KEY`")
        st.info("💡 You can still use the app, but sentiment analysis requires an API key.")
    
    st.markdown("---")
    
    # Text input
    user_text = st.text_area(
        "How are you feeling today?",
        placeholder="Type your thoughts here... e.g., 'I'm feeling stressed about work but excited about my new project!'",
        height=150,
        help="Share anything about your mood, feelings, or what's on your mind"
    )
    
    # Analyze button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        analyze_button = st.button("🔍 Analyze Mood", type="primary", use_container_width=True)
    
    # Process analysis
    if analyze_button:
        if not user_text or len(user_text.strip()) == 0:
            st.warning("⚠️ Please enter some text about how you're feeling.")
        else:
            with st.spinner("🤖 Coach Dembélé is analyzing your mood..."):
                sentiment, message = analyze_sentiment_with_openai(user_text.strip())
                
                if sentiment is None:
                    # Error occurred
                    st.error(f"❌ {message}")
                else:
                    # Display results
                    st.markdown("---")
                    st.markdown("## 📊 Analysis Results")
                    
                    # Sentiment badge
                    sentiment_colors = {
                        "positive": "🟢",
                        "neutral": "🟡",
                        "negative": "🔴"
                    }
                    
                    sentiment_labels = {
                        "positive": "Positive 😊",
                        "neutral": "Neutral 😐",
                        "negative": "Negative 😔"
                    }
                    
                    col1, col2, col3 = st.columns([1, 2, 1])
                    with col2:
                        st.markdown(f"""
                        <div style="text-align: center; padding: 1rem; background: {'#d4edda' if sentiment == 'positive' else '#fff3cd' if sentiment == 'neutral' else '#f8d7da'}; 
                                    border-radius: 10px; margin: 1rem 0;">
                            <h3>{sentiment_colors.get(sentiment, '⚪')} Sentiment: {sentiment_labels.get(sentiment, sentiment.title())}</h3>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Motivational message
                    st.markdown("---")
                    st.markdown("## 👨‍🏫 Coach Dembélé's Message")
                    
                    st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                padding: 1.5rem; border-radius: 15px; color: white; margin: 1rem 0;">
                        <p style="font-size: 1.1rem; line-height: 1.6; margin: 0;">{message}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Store in session state for history
                    if 'mood_history' not in st.session_state:
                        st.session_state.mood_history = []
                    
                    from datetime import datetime
                    st.session_state.mood_history.insert(0, {
                        'text': user_text.strip(),
                        'sentiment': sentiment,
                        'message': message,
                        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    })
    
    # Show history
    if 'mood_history' in st.session_state and len(st.session_state.mood_history) > 0:
        st.markdown("---")
        st.markdown("## 📜 Your Mood History")
        
        with st.expander(f"View {len(st.session_state.mood_history)} previous analysis(es)", expanded=False):
            for i, entry in enumerate(st.session_state.mood_history[:10]):  # Show last 10
                sentiment_colors = {
                    "positive": "🟢",
                    "neutral": "🟡",
                    "negative": "🔴"
                }
                
                st.markdown(f"""
                <div style="border-left: 4px solid {'#28a745' if entry['sentiment'] == 'positive' else '#ffc107' if entry['sentiment'] == 'neutral' else '#dc3545'}; 
                            padding: 1rem; margin: 0.5rem 0; background: #f8f9fa; border-radius: 5px;">
                    <strong>{sentiment_colors.get(entry['sentiment'], '⚪')} {entry['sentiment'].title()}</strong> - {entry['timestamp']}<br>
                    <em>"{entry['text'][:100]}{'...' if len(entry['text']) > 100 else ''}"</em>
                </div>
                """, unsafe_allow_html=True)
                
                if i < len(st.session_state.mood_history[:10]) - 1:
                    st.markdown("<br>", unsafe_allow_html=True)
    
    # Instructions
    st.markdown("---")
    st.markdown("### 💡 How it works:")
    st.markdown("""
    1. **Type your thoughts** - Share how you're feeling in the text box above
    2. **Click Analyze Mood** - Our AI analyzes the sentiment (positive, neutral, or negative)
    3. **Get your pep talk** - Coach Dembélé gives you a personalized motivational message
    4. **Track your history** - View your previous mood analyses below
    """)
    
    st.info("🔒 **Privacy Note:** Your text is sent to OpenAI for analysis but is not stored permanently. Only your analysis results are saved in your browser session.")




