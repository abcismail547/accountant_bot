# 💰 Hiseb Rokkhok - Telegram Expense Tracker Bot

[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Telegram Bot API](https://img.shields.io/badge/Telegram%20Bot%20API-22.5-blue.svg)](https://python-telegram-bot.org/)
[![Google Sheets API](https://img.shields.io/badge/Google%20Sheets%20API-v4-green.svg)](https://developers.google.com/sheets/api)
[![made with love](https://img.shields.io/badge/made%20with-%E2%9D%A4%EF%B8%8F-ff69b4.svg)](https://github.com/mohaakash/hiseb-rokkhok)

A smart Telegram bot that helps you track daily expenses using natural language processing powered by Google Gemini AI. All your expenses are neatly organized in a Google Sheet.

## ✨ Features

- 📝 **Natural Language Input**: Simply type `"dinner 150 taka at local restaurant"`.
- 🧠 **AI-Powered Parsing**: Uses Google Gemini to understand and parse your expense messages.
- ☁️ **Google Sheets Integration**: Automatically saves your expenses to a designated Google Sheet.
- 📊 **Expense Reporting**: View your expenses by month or a specific date right from the bot.
- 📸 **Receipt Scanning (Coming Soon!)**: Future updates will include receipt scanning capabilities.

## 🚀 How to Use

### Adding Expenses

- **Text Message**: Send a message to the bot with your expense details. For example:
  - `"dinner 150 taka at local restaurant"`
  - `"bought groceries 500 tk"`
  - `"coffee 80"`

### Viewing Expenses

- `/start` - Get a welcome message and instructions.
- `/thismonth` - View all your expenses for the current month.
- `/month YYYY MM` - View expenses for a specific month (e.g., `/month 2024 09`).
- `/date YYYY-MM-DD` - View expenses for a specific date (e.g., `/date 2024-09-30`).

## 📁 Project Structure

```
hiseb_rokkhok/
│
├── bot.py                  # Main entry point for the Telegram bot
├── bot_handlers.py         # Handlers for Telegram commands and messages
├── config.py               # Configuration management for API keys and settings
├── expense_parser.py       # Expense parsing using Gemini AI and regex
├── sheets_handler.py       # Handles all Google Sheets operations
│
├── .env                    # Environment variables
├── credentials.json        # Google Service Account key
├── requirements.txt        # Python dependencies
└── readme.md               # This file
```

## 🛠️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/hiseb-rokkhok.git
cd hiseb-rokkhok
```

### 2. Create a Virtual Environment and Install Dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Set up Google Sheets API

1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Create a new project.
3.  Enable the **Google Sheets API**.
4.  Create a **Service Account** under "Credentials".
5.  Download the JSON key file and save it as `credentials.json` in the project root.
6.  Create a new Google Sheet and add the following headers in the first row: `Date`, `Time`, `Amount`, `Description`, `Place`.
7.  Share the Google Sheet with the service account's email address (found in your `credentials.json` file).

### 4. Set up Telegram Bot

1.  Message [@BotFather](https://t.me/botfather) on Telegram.
2.  Use the `/newbot` command to create a new bot.
3.  Copy the API token you receive.

### 5. Set up Gemini API

1.  Go to [Google AI Studio](https://makersuite.google.com/app/apikey).
2.  Create an API key.

### 6. Configure Environment Variables

Create a `.env` file in the project root and add the following:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
GOOGLE_SHEET_ID=your_google_sheet_id_here
```

### 7. Run the Bot

```bash
python bot.py
```

## ⚙️ Configuration

All configurations are managed in the `config.py` file, which loads variables from the `.env` file.

-   `TELEGRAM_BOT_TOKEN`: Your Telegram bot's API token.
-   `GEMINI_API_KEY`: Your Google Gemini API key.
-   `GOOGLE_SHEET_ID`: The ID of your Google Sheet (found in the URL).
-   `CREDENTIALS_FILE`: The name of your Google Service Account credentials file (default: `credentials.json`).
-   `SCOPES`: The Google API scopes required for the application.
-   `SHEET_NAME` and `SHEET_RANGE`: The name and range of the sheet where expenses will be saved.

## 📦 Dependencies

The project's dependencies are listed in the `requirements.txt` file. Key libraries include:

-   `python-telegram-bot`: For interacting with the Telegram Bot API.
-   `google-api-python-client`: For working with the Google Sheets API.
-   `google-auth-oauthlib`: For authentication with Google services.
-   `python-dotenv`: For managing environment variables.
-   `google-generativeai`: For using the Google Gemini AI.

## 🤝 Contributing

Contributions are welcome! If you have ideas for new features or improvements, feel free to open an issue or submit a pull request.

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

Made with ❤️ by [Your Name](https://github.com/mohaakash)
