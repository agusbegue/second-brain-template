#!/usr/bin/env python3
"""Print the reminders in user/state/now.md that came due after SINCE and up to NOW.

  remind.py SINCE NOW      times as ISO 8601, for example 2026-12-30T12:07:00Z
"""
import re, sys
from datetime import date, datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

NOW_FILE = Path(__file__).resolve().parents[2] / "user/state/now.md"
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
LINE = re.compile(r"- (\S+) (\d{2}):(\d{2}) (\S.*)")


def read(text):
    """Return (time zone, reminders, problems)."""
    zone, found, problems = None, [], []
    m = re.search(r"^Time zone:[ \t]*(\S+)[ \t]*$", text, re.M)
    try:
        zone = ZoneInfo(m[1])
    except Exception:
        problems.append("user/state/now.md needs a line like `Time zone: America/Bogota`")
    section = re.search(r"^## Reminders[ \t]*\n(.*?)(?=^#|\Z)", text, re.S | re.M)
    if not section:
        problems.append("user/state/now.md needs a `## Reminders` heading")
    for line in (section[1] if section else "").splitlines():
        line = line.rstrip()
        if not line:
            continue
        m = LINE.fullmatch(line)
        try:
            rule = m[1] if m[1] in ("daily", "weekdays", "weekends", *DAYS) else date.fromisoformat(m[1])
            found.append((rule, time(int(m[2]), int(m[3])), m[4]))
        except (TypeError, ValueError):
            problems.append(f"user/state/now.md, reminder not understood: `{line}`. Write it like `- 2026-12-31 09:00 call Ana`")
    return zone, found, problems


def matches(rule, day):
    return (rule in (day, "daily", DAYS[day.weekday()])
            or rule == ("weekdays" if day.weekday() < 5 else "weekends"))


def due(text, since, now):
    zone, reminders, _ = read(text)
    zone = zone or ZoneInfo("UTC")
    since, now = (t.astimezone(zone) for t in (since, now))
    days = [since.date() + timedelta(days=n) for n in range((now.date() - since.date()).days + 1)]
    return [message for rule, at, message in reminders
            if any(matches(rule, d) and since < datetime.combine(d, at, zone) <= now for d in days)]


if __name__ == "__main__":
    now = datetime.fromisoformat(sys.argv[2].replace("Z", "+00:00"))
    since = datetime.fromisoformat((sys.argv[1] or sys.argv[2]).replace("Z", "+00:00"))
    if not sys.argv[1]:
        since = now - timedelta(hours=1)                   # the first run
    since = max(since, now - timedelta(days=1))
    for message in due(NOW_FILE.read_text(encoding="utf-8"), since, now):
        print(message)
