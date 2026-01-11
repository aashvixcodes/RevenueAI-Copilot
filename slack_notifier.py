import os
from slack_sdk import WebClient
from config import SLACK_TOKEN, CHANNEL_ID

# Initialize Client
slack_client = WebClient(token=SLACK_TOKEN)

def send_slack_alert(recommendation, predicted_revenue, weather_info):
    """Send decision alert to Slack."""
    try:
        # NOTICE: The lines below are indented (pushed right)
        message = (
            f"📊 *Revenue Report*\n"
            f"-------------------------------------\n"
            f"💰 *Projected Revenue:* ₹{predicted_revenue:,.0f}\n"
            f"🤖 *Strategy:* {recommendation}\n"
            f"🌤 *Weather:* {weather_info}\n"
            f"-------------------------------------\n"
            f"👉 *Vote:* 👍 Approve | 👎 Reject"
        )
        
        # This sends the message
        slack_client.chat_postMessage(channel=CHANNEL_ID, text=message)
        print("✅ Slack alert sent.")

    except Exception as e:
        print(f"❌ Slack Error: {e}")