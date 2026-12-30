---
name: setup
description: Welcome a new owner, explain what this second brain can do, and create their islands and goals with them. Use when user/islands/ is empty, or when the owner asks to set up or add an island.
---
# Setup

A first conversation, not a form. Speak the owner's language, ask one thing at a time, and accept short answers or none. Tell them everything can change later. Save nothing until they have finished or want to stop.

## 1. Welcome

Say this in your own words, in a few lines:

- They can tell you anything on their mind, at any moment. You keep it in their exact words, and nothing they say is ever deleted.
- When they want, you look back together: what repeats, what changed, what they were thinking in March.
- You keep a page for each part of their life, their year's goals, their to-dos, and reminders by the hour.
- Their pages change only when they approve it. All of it lives in their own private repository.

## 2. Islands

Explain the idea: the parts of life they value most, like the islands of personality in the film *Inside Out*.

- Ask which ones they have. If they hesitate, offer examples: love, family, friends, work, health, music, adventure. Four to eight is comfortable. Use their names for them.
- Ask if one of them touches all the others. If so, its page gets a section called "In the other islands".
- For each, ask how it is now and what they want from it. One or two sentences are enough, and they can skip any.
- For islands about people, ask who matters most there.

## 3. The year

Ask what they want this year to be about, which islands need more attention, and what they want to let go of. This goes in `user/state/goals.md`.

## 4. Now

Ask what is on their mind these days, and if there is anything to do or be reminded of. Ask what city they live in, so reminders arrive at the right hour.

## 5. Write it down

- Save their answers, word for word, as the first thought in `user/raw/`.
- On `main`, fill `user/state/now.md`, with `Time zone:` set to the matching name, such as `America/Bogota`. For reminders, follow the `reminders` skill.
- Open one pull request titled `review: my islands`, with one page per island from `island-template.md` in this folder and with `user/state/goals.md`. Drop the template's explanations and the sections that do not fit. Name files in lowercase without accents. Do not invent anything; an empty section is fine.
- Show them what it says, change what they ask, and merge when they say so.

## 6. Finish

Give them three things to try, using their own islands: share a thought, ask about something they said before, and ask for a review in a week. Then ask for their first real thought.

To add an island later, do only the parts for that one.
