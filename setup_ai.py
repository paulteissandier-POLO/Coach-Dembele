"""
AI Setup Script for Training Ground App
Helps users configure AI features
"""

import os
import sys

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("🔍 Checking AI dependencies...")
    
    required_packages = [
        'streamlit',
        'pandas', 
        'numpy',
        'scikit-learn',
        'altair',
        'plotly'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package}")
    
    if missing_packages:
        print(f"\n📦 Installing missing packages: {', '.join(missing_packages)}")
        os.system(f"pip install {' '.join(missing_packages)}")
    else:
        print("\n✅ All dependencies are installed!")

def check_openai():
    """Check OpenAI configuration"""
    print("\n🤖 Checking OpenAI configuration...")
    
    api_key = os.getenv('OPENAI_API_KEY')
    
    if api_key:
        print("✅ OpenAI API key found!")
        print("🚀 Advanced AI features enabled!")
        return True
    else:
        print("⚠️  OpenAI API key not found")
        print("💡 You can still use basic AI features (rule-based)")
        print("🔗 To enable advanced AI, set OPENAI_API_KEY environment variable")
        return False

def test_ai_service():
    """Test AI service functionality"""
    print("\n🧪 Testing AI service...")
    
    try:
        from services.ai_service import ai_coach
        
        # Test rule-based AI
        test_data = {
            'mood': 7,
            'energy': 6,
            'habits_today': 3,
            'current_streak': 5,
            'recent_performance': 'Good'
        }
        
        message = ai_coach.get_personalized_message(test_data)
        print(f"✅ AI message generated: {message[:50]}...")
        
        suggestions = ai_coach.get_habit_suggestions([], test_data)
        print(f"✅ AI suggestions generated: {len(suggestions)} suggestions")
        
        # Test pattern analysis
        analysis = ai_coach.analyze_patterns([], [])
        print(f"✅ Pattern analysis working: {len(analysis.get('insights', []))} insights")
        
        print("🎉 AI service is working perfectly!")
        return True
        
    except Exception as e:
        print(f"❌ AI service test failed: {e}")
        print("💡 This might be due to missing dependencies. Let's try installing them...")
        return False

def main():
    """Main setup function"""
    print("🏈 Training Ground AI Setup")
    print("=" * 40)
    
    # Check dependencies
    check_dependencies()
    
    # Check OpenAI
    openai_available = check_openai()
    
    # Test AI service
    ai_working = test_ai_service()
    
    print("\n" + "=" * 40)
    print("📋 Setup Summary:")
    print(f"✅ Dependencies: {'OK' if ai_working else 'Issues'}")
    print(f"🤖 OpenAI: {'Enabled' if openai_available else 'Disabled (using rule-based AI)'}")
    print(f"🧠 AI Service: {'Working' if ai_working else 'Not working'}")
    
    if ai_working:
        print("\n🎉 Setup complete! Your AI features are ready!")
        print("🚀 Run 'streamlit run app.py' to start the app")
    else:
        print("\n⚠️  Setup incomplete. Please check the errors above.")
        print("💡 Try running: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
