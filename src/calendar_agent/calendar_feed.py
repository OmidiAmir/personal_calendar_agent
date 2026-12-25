"""Download a calendar from its private link."""

import os

import requests
from dotenv import load_dotenv


def download_calendar(url: str) -> str:
    """Return the calendar as iCalendar (ICS) text."""
    url = url.replace("webcal://", "https://", 1)
    response = requests.get(url, timeout=20)
    if response.status_code != 200:
        raise RuntimeError(f"Calendar download failed with status {response.status_code}.")
    response.encoding = "utf-8"
    if "BEGIN:VCALENDAR" not in response.text:
        raise RuntimeError("The link did not return a calendar.")
    return response.text


if __name__ == "__main__":
    load_dotenv()
    calendar_text = download_calendar(os.environ["APPLE_CALENDAR_URL"])
    print("Connected. Events found:", calendar_text.count("BEGIN:VEVENT"))

    print(calendar_text[:1000])