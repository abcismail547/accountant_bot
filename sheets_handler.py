from datetime import datetime
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
import config


def get_sheets_service():
    """Initialize and return Google Sheets service"""
    creds = Credentials.from_service_account_file(
        config.CREDENTIALS_FILE, 
        scopes=config.SCOPES
    )
    service = build('sheets', 'v4', credentials=creds)
    return service


def save_to_sheet(expense_data):
    """Save expense data to Google Sheet"""
    try:
        service = get_sheets_service()
        sheet = service.spreadsheets()
        
        # Prepare row data
        date_str = datetime.now().strftime('%Y-%m-%d')
        time_str = datetime.now().strftime('%H:%M:%S')
        
        row = [
            date_str,
            time_str,
            expense_data['amount'],
            expense_data['description'],
            expense_data['place']
        ]
        
        # Append to sheet
        body = {'values': [row]}
        result = sheet.values().append(
            spreadsheetId=config.SPREADSHEET_ID,
            range=config.SHEET_RANGE,
            valueInputOption='RAW',
            body=body
        ).execute()
        
        return True
    except Exception as e:
        print(f"Error saving to sheet: {e}")
        return False


def get_monthly_expenses(year, month):
    """Get expenses for a specific month"""
    try:
        service = get_sheets_service()
        sheet = service.spreadsheets()
        
        # Read all data
        result = sheet.values().get(
            spreadsheetId=config.SPREADSHEET_ID,
            range=config.SHEET_RANGE
        ).execute()
        
        values = result.get('values', [])
        
        if not values:
            return []
        
        # Filter by month
        monthly_data = []
        target_date = f"{year}-{month:02d}"
        
        for row in values[1:]:  # Skip header
            if len(row) >= 3 and row[0].startswith(target_date):
                monthly_data.append({
                    'date': row[0],
                    'time': row[1] if len(row) > 1 else '',
                    'amount': float(row[2]) if len(row) > 2 else 0,
                    'description': row[3] if len(row) > 3 else '',
                    'place': row[4] if len(row) > 4 else ''
                })
        
        return monthly_data
    except Exception as e:
        print(f"Error reading from sheet: {e}")
        return []


def get_expenses_by_date(date_str):
    """Get expenses for a specific date"""
    try:
        service = get_sheets_service()
        sheet = service.spreadsheets()
        
        result = sheet.values().get(
            spreadsheetId=config.SPREADSHEET_ID,
            range=config.SHEET_RANGE
        ).execute()
        
        values = result.get('values', [])
        
        if not values:
            return []
        
        daily_data = []
        for row in values[1:]:  # Skip header
            if len(row) >= 3 and row[0] == date_str:
                daily_data.append({
                    'date': row[0],
                    'time': row[1] if len(row) > 1 else '',
                    'amount': float(row[2]) if len(row) > 2 else 0,
                    'description': row[3] if len(row) > 3 else '',
                    'place': row[4] if len(row) > 4 else ''
                })
        
        return daily_data
    except Exception as e:
        print(f"Error reading from sheet: {e}")
        return []
