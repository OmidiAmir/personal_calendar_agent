# Personal Calendar Agent

Copies events from several calendars into Google Calendar, and will let me
ask questions and add events through Telegram.

> Work in progress. The AI agent is planned; see the roadmap below.
## Roadmap

- [x] Project structure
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

## Privacy

Keys, calendar links and personal data stay in `.env` and `data/`, which are not uploaded.