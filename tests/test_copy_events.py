from datetime import datetime, timezone

from calendar_agent.copy_events import make_id, to_google
from calendar_agent.events import Event

MEETING = Event(
    uid="meeting",
    title="Team meeting",
    start=datetime(2027, 1, 4, 15, tzinfo=timezone.utc),
    end=datetime(2027, 1, 4, 16, tzinfo=timezone.utc),
    all_day=False,
)
HOLIDAY = Event(
    uid="holiday",
    title="Holiday",
    start=datetime(2027, 1, 6, tzinfo=timezone.utc),
    end=datetime(2027, 1, 7, tzinfo=timezone.utc),
    all_day=True,
)


def test_same_event_always_gets_the_same_id():
    assert make_id(MEETING) == make_id(MEETING)
    assert make_id(MEETING) != make_id(HOLIDAY)


def test_all_day_event_has_a_date_without_a_time():
    assert to_google(HOLIDAY)["start"] == {"date": "2027-01-06"}
    assert "dateTime" in to_google(MEETING)["start"]