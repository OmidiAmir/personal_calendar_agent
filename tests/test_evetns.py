from datetime import date

from calendar_agent.events import read_events

# Invented events, not real appointments
CALENDAR = """BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//test//EN
BEGIN:VEVENT
UID:weekly
SUMMARY:Team meeting
DTSTART:20270104T150000Z
DTEND:20270104T160000Z
RRULE:FREQ=WEEKLY;COUNT=3
EXDATE:20270111T150000Z
END:VEVENT
BEGIN:VEVENT
UID:holiday
SUMMARY:Holiday
DTSTART;VALUE=DATE:20270106
DTEND;VALUE=DATE:20270107
END:VEVENT
BEGIN:VEVENT
UID:old
SUMMARY:Old event
DTSTART:20200101T100000Z
DTEND:20200101T110000Z
END:VEVENT
END:VCALENDAR
""".replace("\n", "\r\n")


def test_reads_only_events_in_the_period():
    events = read_events(CALENDAR, first_day=date(2027, 1, 1))
    assert [event.title for event in events] == ["Team meeting", "Holiday", "Team meeting"]


def test_detects_all_day_events():
    events = read_events(CALENDAR, first_day=date(2027, 1, 1))
    assert [event.all_day for event in events] == [False, True, False]