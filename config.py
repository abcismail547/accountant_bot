import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Telegram Bot Configuration
TELEGRAM_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

# Gemini API Configuration
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# Google Sheets Configuration
SPREADSHEET_ID = os.getenv('GOOGLE_SHEET_ID')
CREDENTIALS_FILE = 'credentials.json'
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

# Sheet Configuration
SHEET_NAME = 'Sheet1'
SHEET_RANGE = 'Sheet1!A:E'
