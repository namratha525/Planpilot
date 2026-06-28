from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from datetime import datetime, timedelta


def get_calendar_service(access_token: str):
    creds = Credentials(token=access_token)
    return build("calendar", "v3", credentials=creds)


def get_free_slots(access_token: str, days_ahead: int = 3) -> list:
    service = get_calendar_service(access_token)
    now = datetime.utcnow()
    end = now + timedelta(days=days_ahead)

    events_result = service.events().list(
        calendarId="primary",
        timeMin=now.isoformat() + "Z",
        timeMax=end.isoformat() + "Z",
        singleEvents=True,
        orderBy="startTime",
    ).execute()

    busy_slots = []
    for event in events_result.get("items", []):
        start = event["start"].get("dateTime", event["start"].get("date"))
        end_time = event["end"].get("dateTime", event["end"].get("date"))
        busy_slots.append({"start": start, "end": end_time})

    return busy_slots


def create_event(access_token: str, title: str, start_time: datetime, duration_min: int):
    service = get_calendar_service(access_token)
    end_time = start_time + timedelta(minutes=duration_min)
    event = {
        "summary": f"[LifeSaver] {title}",
        "start": {"dateTime": start_time.isoformat(), "timeZone": "Asia/Kolkata"},
        "end": {"dateTime": end_time.isoformat(), "timeZone": "Asia/Kolkata"},
        "reminders": {"useDefault": False, "overrides": [{"method": "popup", "minutes": 10}]},
    }
    return service.events().insert(calendarId="primary", body=event).execute()
