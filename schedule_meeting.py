import datetime
import pytz
from google.oauth2 import service_account
from googleapiclient.discovery import build

def schedule_meeting():
    # Calendar ID and service account credentials
    CALENDAR_ID = 'primary'

    # For testing purposes, use application default credentials
    # You need to set up Google Cloud credentials first:
    # 1. Create a service account in Google Cloud Console
    # 2. Download the JSON key file
    # 3. Set environment variable: export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
    # 4. Enable Google Calendar API for the project

    # Create credentials
    from google.auth import default
    credentials, project_id = default()
    credentials = credentials.with_scopes(['https://www.googleapis.com/auth/calendar'])

    # Build the service
    service = build('calendar', 'v3', credentials=credentials)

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
        calendarId=CALENDAR_ID,
        body=event,
        conferenceDataVersion=1
    ).execute()

    return event

if __name__ == "__main__":
    event = schedule_meeting()
    print("Meeting successfully scheduled!")
    print(f"Event ID: {event['id']}")
    print(f"Meeting Title: {event['summary']}")
    print(f"Start Time: {event['start']['dateTime']}")
    print(f"End Time: {event['end']['dateTime']}")
    print(f"Google Meet Link: {event['hangoutLink']}")
    print(f"Calendar Link: {event['htmlLink']}")
    print(f"Attendees: {[attendee['email'] for attendee in event.get('attendees', [])]}")