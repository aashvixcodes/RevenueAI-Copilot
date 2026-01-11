import os
import sys
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv

# --- FIX FOR WINDOWS EMOJI ERROR ---
sys.stdout.reconfigure(encoding='utf-8')

# Import modules
from config import DATA_FILE_PATH, HYPER_FILE_PATH
from tableau_manager import publish_to_tableau
from slack_notifier import send_slack_alert
from groq_ai import get_ai_recommendation

# Load environment variables
load_dotenv()

def generate_mock_data():
    """Generates synthetic revenue data for demonstration."""
    data = {
        'date': [datetime.now().strftime("%Y-%m-%d")],
        'revenue': [85000 + (datetime.now().day * 100)],  # Dynamic variation
        'marketing_spend': [5000],
        'weather': ["Clear Sky"]
    }
    df = pd.DataFrame(data)
    
    # Append to existing CSV if it exists, else create new
    if os.path.exists(DATA_FILE_PATH):
        df.to_csv(DATA_FILE_PATH, mode='a', header=False, index=False)
    else:
        df.to_csv(DATA_FILE_PATH, index=False)
    
    return df.iloc[-1]

def main():
    print("🚀 RevenueAI Copilot Starting...")

    try:
        # 1. Data Generation
        print("📊 Generating Data...")
        latest_data = generate_mock_data()
        current_revenue = latest_data['revenue']
        weather_info = latest_data['weather']

        # 2. AI Analysis
        print("🤖 Analyzing with Groq AI...")
        recommendation = get_ai_recommendation(current_revenue, weather_info)

        # 3. Update Tableau
        print("📈 Updating Tableau Cloud...")
        publish_to_tableau()

        # 4. Slack Alert
        print("💬 Sending Slack Alert...")
        send_slack_alert(recommendation, current_revenue, weather_info)

        print("✅ Pipeline Execution Complete.")

    except Exception as e:
        print(f"❌ Critical Error: {e}")

if __name__ == "__main__":
    main()