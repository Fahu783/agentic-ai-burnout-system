# Calendar tool: inserts simple events using service account credentials.
from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime, timedelta
import os

# Path to JSON service account - set GOOGLE_APPLICATION_CREDENTIALS env var or modify path.
SERVICE_ACCOUNT_FILE = os.getenv('GOOGLE_APPLICATION_CREDENTIALS', './keys/service-account.json')
SCOPES = ['https://www.googleapis.com/auth/calendar']

def get_service():
    creds = service_account.Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
    service = build('calendar', 'v3', credentials=creds)
    return service

def schedule_break(user_id, minutes_from_now=5, duration_minutes=15, calendar_id='primary'):
    try:
        service = get_service()
        start = datetime.utcnow() + timedelta(minutes=minutes_from_now)
        end = start + timedelta(minutes=duration_minutes)
        event = {
            'summary': 'Wellness Break (auto)',
            'description': f'Auto-scheduled by Agent for {user_id}',
            'start': {'dateTime': start.isoformat()+'Z'},
            'end': {'dateTime': end.isoformat()+'Z'}
        }
        created = service.events().insert(calendarId=calendar_id, body=event).execute()
        return created.get('id')
    except Exception as e:
        # For demo environments without credentials, just return None
        return None
