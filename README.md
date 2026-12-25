# Assistant

A small personal assistant that brings my calendars together in Google Calendar.

> Work in progress. Features are added step by step.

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