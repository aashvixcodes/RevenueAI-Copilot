import os
from dotenv import load_dotenv

# Load ENV
load_dotenv()

# 1. Check Slack Token
token = os.getenv('SLACK_TOKEN')
print("--- SLACK CHECK ---")
if token:
    print(f"✅ Token Found: {token[:5]}...***** (Hidden)")
    if token.startswith("xoxb-"):
        print("✅ Format Looks Good (Starts with xoxb)")
    else:
        print("❌ Format Wrong! Should start with 'xoxb-'")
else:
    print("❌ Slack Token is EMPTY. Python cannot read .env file.")

# 2. Check Tableau Version in Code
from tableau_updater import config
print("\n--- TABLEAU CHECK ---")
try:
    version = config['revenue_copilot_env']['api_version']
    print(f"ℹ️ Configured API Version: {version}")
    
    if version == '3.27':
        print("✅ Version is Correct (3.27)")
    else:
        print(f"❌ Version is WRONG! It is still {version}. Change it to 3.27")
except:
    print("❌ Could not read config dictionary.")