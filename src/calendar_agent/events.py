"""Turn calendar text into a simple list of upcoming events."""

import os
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta

import recurring_ical_events
from dotenv import load_dotenv
from icalendar import Calendar

from calendar_agent.calendar_feed import download_calendar


@dataclass
class Event:
    uid: str
    title: str
    start: datetime
    end: datetime
    all_day: bool


def to_local(value: date | datetime) -> datetime:
    """Convert a calendar date or time to this computer's local time."""
    if isinstance(value, datetime):
        return value.astimezone()
    return datetime.combine(value, time.min).astimezone()


def read_events(calendar_text: str, first_day: date, days: int = 30) -> list[Event]:
    """Return the events in the chosen period, sorted by start time."""
    calendar = Calendar.from_ical(calendar_text)
    last_day = first_day + timedelta(days=days)

    events = []
    for item in recurring_ical_events.of(calendar).between(first_day, last_day):
        if item.get("STATUS") == "CANCELLED":
            continue
        events.append(
            Event(
                uid=str(item["UID"]),
                title=str(item.get("SUMMARY", "(no title)")),
                start=to_local(item.start),
                end=to_local(item.end),
                all_day=not isinstance(item.start, datetime),
            )
        )
    return sorted(events, key=lambda event: event.start)


if __name__ == "__main__":
    load_dotenv()
    text = download_calendar(os.environ["APPLE_CALENDAR_URL"])
    events = read_events(text, first_day=date.today())
    print(f"{len(events)} events in the next 30 days\n")
    for event in events:
        when = "all day" if event.all_day else f"{event.start:%H:%M}"
        print(f"{event.start:%a %Y-%m-%d}  {when:>7}  {event.title}")