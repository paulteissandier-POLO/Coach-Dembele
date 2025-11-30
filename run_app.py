#!/usr/bin/env python3
"""
GameDay Mindset - Football-themed Morning Motivator and Discipline Coach

Run this script to start the Streamlit app.

Usage:
    python run_app.py

Or directly with Streamlit:
    streamlit run app.py
"""

import subprocess
import sys
import os

def check_requirements():
    """Check if required packages are installed"""
    try:
        import streamlit
        import altair
        import pandas
        import plotly
        print("✅ All required packages are installed!")
        return True
    except ImportError as e:
        print(f"❌ Missing required package: {e}")
        print("Please install requirements: pip install -r requirements.txt")
        return False

def main():
    """Main function to run the app"""
    print("🏈 GameDay Mindset - Starting up...")
    print("👨‍🏫 Coach Dembélé is ready to train you!")
    
    # Check if we're in the right directory
    if not os.path.exists("app.py"):
        print("❌ Error: app.py not found. Please run this script from the project root directory.")
        sys.exit(1)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Run the Streamlit app
    print("🚀 Launching Streamlit app...")
    print("📱 The app will open in your default web browser.")
    print("🔄 To stop the app, press Ctrl+C in this terminal.")
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Thanks for using GameDay Mindset! See you tomorrow!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running Streamlit: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()



