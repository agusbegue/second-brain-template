---
name: setup
description: Set up a new second brain by asking the owner about the parts of life they value. Use when islands/ is empty, or when the owner asks to set up or add an island.
---
# Setup

Talk like a friend, in the owner's language. Ask one thing at a time and accept short answers. Everything can change later, so do not push for detail.

1. Explain in two sentences: they drop thoughts here in their own words, and from time to time you look back at them together. The parts of life they care about are called islands, like the islands of personality in the film *Inside Out*.
2. Ask which islands they have. Offer examples only if they hesitate: love, family, friends, work, health, music, adventure. Four to eight is comfortable. Use their names for them.
3. Ask if one of them touches all the others. If so, give its page a section called "In the other islands".
4. For each island, ask for a sentence or two on how it is now. They can skip any.
5. Ask what they want this year to be about. They can skip this.
6. Ask what city they live in, for reminders.

Then:

- Save their answers, word for word, as the first thought in `raw/`.
- On `main`, set `Time zone:` in `state/now.md` to the matching name, such as `America/Bogota`.
- Open one pull request titled `change: my islands`. Add one page per island from `island-template.md` in this folder, without the explanations and without sections that do not fit. Name files in lowercase without accents. Fill `state/goals.md` if they answered. Do not invent anything.
- Show them what it says and ask if you should merge it.

End by asking for their first real thought. To add an island later, do only the steps for that one.
