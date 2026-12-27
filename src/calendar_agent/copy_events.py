"""Copy upcoming events into the Google calendar."""

import hashlib
import os
import sys
from datetime import date

from dotenv import load_dotenv
from googleapiclient.errors import HttpError

from calendar_agent.calendar_feed import download_calendar
from calendar_agent.events import Event, read_events
from calendar_agent.google_calendar import connect


def make_id(event: Event) -> str:
    """Return the same ID every time for the same event."""
    text = f"{event.uid}|{event.start.timestamp()}"
    return hashlib.sha256(text.encode()).hexdigest()


def to_google(event: Event) -> dict:
    """Convert an Event to the format Google expects."""
    if event.all_day:
        start = {"date": event.start.date().isoformat()}
        end = {"date": event.end.date().isoformat()}
    else:
        start = {"dateTime": event.start.isoformat()}
        end = {"dateTime": event.end.isoformat()}
    return {"id": make_id(event), "summary": event.title, "start": start, "end": end}


def copy_event(service, calendar_id: str, event: Event) -> bool:
    """Copy one event. Return False if it was copied before."""
    try:
        service.events().insert(calendarId=calendar_id, body=to_google(event)).execute()
        return True
    except HttpError as error:
        if error.resp.status == 409:
            return False
        raise


if __name__ == "__main__":
    load_dotenv()
    text = download_calendar(os.environ["APPLE_CALENDAR_URL"])
    events = read_events(text, first_day=date.today())

    if "--copy" not in sys.argv:
        print(f"Preview: {len(events)} events would be copied. Add --copy to do it.")
        sys.exit()

    service = connect()
    results = [copy_event(service, os.environ["GOOGLE_CALENDAR_ID"], event) for event in events]
    print("Copied:", results.count(True))
    print("Already there:", results.count(False))