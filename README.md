# Personal Calendar Agent

Copies events from several calendars into Google Calendar, and will let me
ask questions and add events through Telegram.

> Work in progress. The AI agent is planned; see the roadmap below.
## Roadmap

- [x] Project structure
- [x] Connect to an iCloud calendar through a read-only link
- [ ] Read events from one calendar
- [ ] Copy events to Google Calendar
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

## Privacy

Keys, calendar links and personal data stay in `.env` and `data/`, which are not uploaded.

## Usage

```powershell
python -m calendar_agent.events   # show the next 30 days
python -m pytest                  # run the tests
```


