import os
from dotenv import load_dotenv

# Load variables from the hidden .env file
load_dotenv()

# ==============================================
#  CONFIGURATION SETTINGS
# ==============================================

# --- 1. LOCAL FILE PATHS ---
# Names of the files created by the script
DATA_FILE_PATH = 'data.csv'
HYPER_FILE_PATH = 'revenue_data.hyper'

# --- 2. SLACK CREDENTIALS ---
# These pull secret values from your .env file
SLACK_TOKEN = os.getenv("SLACK_TOKEN")
CHANNEL_ID = os.getenv("SLACK_CHANNEL_ID", "#general") 

# --- 3. GROQ AI CREDENTIALS ---
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# --- 4. TABLEAU CLOUD CREDENTIALS ---
TABLEAU_SERVER = os.getenv("TABLEAU_SERVER_URL")
TABLEAU_SITE_ID = os.getenv("TABLEAU_SITE_ID", "")  # Empty string is fine for default sites
TABLEAU_TOKEN_NAME = os.getenv("TABLEAU_TOKEN_NAME")
TABLEAU_TOKEN_VALUE = os.getenv("TABLEAU_TOKEN_VALUE")

# Name of the Project Folder in Tableau Cloud where file will be uploaded
TABLEAU_PROJECT_NAME = "RevenueGenie"