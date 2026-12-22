import datetime
import pytz
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import pickle
import os.path
import webbrowser

# If modifying these SCOPES, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/calendar']

TOKEN_FILE = 'token.json'
CREDENTIALS_FILE = 'credentials.json'

def get_calendar_service():
    creds = None

    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first time.
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # Check if we have client secrets
            if not os.path.exists(CREDENTIALS_FILE):
                print("⚠️  Google Calendar API credentials not found!")
                print("You need to create a credentials.json file:")
                print("")
                print("1. Go to https://console.cloud.google.com/")
                print("2. Create a new project or select existing one")
                print("3. Enable Google Calendar API")
                print("4. Create OAuth 2.0 Client ID credentials")
                print("5. Download the JSON file and save as 'credentials.json'")
                print("6. Make sure the redirect URI is http://localhost:8080/")
                print("")
                return None

            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=8080)

        # Save the credentials for the next run
        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())

    service = build('calendar', 'v3', credentials=creds)
    return service

def schedule_meeting():
    service = get_calendar_service()
    if not service:
        return None

    # Set up the meeting details
    event_title = "Project Updates Discussion - General Availability"

    # Pakistan Standard Time is UTC+5
    pakistan_tz = pytz.timezone('Asia/Karachi')

    # Meeting time: today at 08:45 PM Pakistan Time
    now = datetime.datetime.now(pakistan_tz)
    meeting_start = datetime.datetime(now.year, now.month, now.day, 20, 45, tzinfo=pakistan_tz)
    meeting_end = meeting_start + datetime.timedelta(minutes=30)

    # Create the event
    event = {
        'summary': event_title,
        'description': "\n".join([
            "Agenda:",
            "1. Project progress updates",
            "2. Current challenges and blockers",
            "3. Next steps and priorities",
            "4. Resource requirements",
            "5. Timeline adjustments if needed",
            "",
            "Preparation:",
            "- Review current project status",
            "- Prepare progress metrics",
            "- List any blockers or concerns",
            "- Have next steps ready"
        ]),
        'start': {
            'dateTime': meeting_start.isoformat(),
            'timeZone': 'Asia/Karachi',
        },
        'end': {
            'dateTime': meeting_end.isoformat(),
            'timeZone': 'Asia/Karachi',
        },
        'attendees': [
            {'email': 'user@example.com'},  # Replace with actual user email
        ],
        'reminders': {
            'useDefault': False,
            'overrides': [
                {'method': 'email', 'minutes': 24 * 60},  # 24 hours before
                {'method': 'popup', 'minutes': 30},       # 30 minutes before
            ],
        },
        'conferenceData': {
            'createRequest': {
                'requestId': 'unique-request-id',
                'conferenceSolutionKey': {
                    'type': 'hangoutsMeet',
                },
                'status': {'statusCode': 'pending'},
            }
        },
        'conferenceSolution': {
            'key': {'type': 'hangoutsMeet'},
            'name': 'Google Meet',
            'iconUri': 'https://example.com/icon.png',
        }
    }

    # Add conference data to the request
    event = service.events().insert(
        calendarId='primary',
        body=event,
        conferenceDataVersion=1
    ).execute()

    return event

if __name__ == "__main__":
    print("🔔 Scheduling meeting...")
    event = schedule_meeting()

    if event:
        print("✅ Meeting successfully scheduled!")
        print(f"📅 Event ID: {event['id']}")
        print(f"📋 Meeting Title: {event['summary']}")
        print(f"📅 Start Time: {event['start']['dateTime']}")
        print(f"📅 End Time: {event['end']['dateTime']}")
        print(f"🔗 Google Meet Link: {event.get('hangoutLink', 'Not available')}")
        print(f"📋 Calendar Link: {event.get('htmlLink', 'Not available')}")
        print(f"📧 Attendees: {[attendee['email'] for attendee in event.get('attendees', [])]}")
    else:
        print("❌ Failed to schedule meeting. Please check the instructions above for setup.")