"""Connect to one Google calendar through a service account."""

import os

from dotenv import load_dotenv
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar.events"]
KEY_FILE = "credentials.json"


def connect():
    """Return an object that can call the Google Calendar API."""
    credentials = Credentials.from_service_account_file(KEY_FILE, scopes=SCOPES)
    return build("calendar", "v3", credentials=credentials)


if __name__ == "__main__":
    load_dotenv()
    service = connect()
    result = service.events().list(calendarId=os.environ["GOOGLE_CALENDAR_ID"], maxResults=10).execute()
    print("Connected to:", result["summary"])
    print("Access level:", result["accessRole"])
    print("Events found:", len(result["items"]))