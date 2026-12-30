---
name: reminders
description: Add, change or remove reminders, one-time or repeating. Use when the owner says "remind me", or wants to be asked something regularly.
---
# Reminders

Reminders are lines under `## Reminders` in `user/state/now.md`. Edit them on `main` and commit as `now: <what>`. Use exactly this format:

```
- 2026-12-31 09:00 wash the dishes
- weekdays 22:00 how was today?
- monday 09:00 plan the week
```

1. **When:** a date as `YYYY-MM-DD`, or `daily`, `weekdays`, `weekends`, or a day of the week in lowercase English.
2. **Time:** `HH:MM`, 24 hours, in the time zone on the `Time zone:` line. If they gave no time, ask.
3. **Message:** in the owner's language.

Keep the heading and the `Time zone:` line as they are. Remove reminders that are done or past when you are editing the file anyway.
Confirm with the day, date and time, and say it arrives within the hour after that.

## How they are sent

`.github/workflows/reminders.yml` runs `scripts/remind.py` from this folder every hour, at minute 7. The script prints what came due since the last run, and the workflow opens a GitHub issue for each one, which notifies the owner. Closing the issue means done.
You cannot send a reminder yourself, and nothing more precise than an hour is possible.
