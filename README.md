# Personal Calendar Agent

Copies events from several calendars into Google Calendar, and will let me
ask questions and add events through Telegram.

> Work in progress. The AI agent is planned; see the roadmap below.
## Roadmap

- [x] Project structure
- [x] Connect to an iCloud calendar through a read-only link
- [x] Connect to Google Calendar with limited access
- [x] Read events from one calendar
- [x] Copy events to Google Calendar
- [ ] Handle changed and cancelled events
- [ ] Run every hour
- [ ] Telegram messages
- [ ] AI agent for questions and new events

## Setup (Windows)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
copy .env.example .env
```

Then add your own keys to `.env`.

To connect an iCloud calendar, turn on **Public Calendar** on icloud.com, copy
the link and save it as `APPLE_CALENDAR_URL` in `.env`. Anyone with this link
can read the calendar, so keep it private.

To connect Google Calendar, create a service account with a JSON key, save the
key as `credentials.json`, and share **one** calendar with the service account's
email. Save that calendar's ID as `GOOGLE_CALENDAR_ID` in `.env`.

## Privacy

Keys, calendar links and personal data stay in `.env` and `data/`, which are not uploaded.

## Usage

```powershell
python -m calendar_agent.events   # show the next 30 days
python -m pytest                  # run the tests
```

python -m calendar_agent.copy_events          # preview only
python -m calendar_agent.copy_events --copy   # copy to Google Calendar
