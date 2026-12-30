---
name: review
description: Read new thoughts and update the islands, goals and self-knowledge through one pull request. Use when the owner wants to review, reflect, connect ideas or look back, for a scheduled review, and for the yearly review.
---
# Review

For a single change the owner asks for, do step 1 and go to Write.

## Gather

1. If a pull request titled `review:` is open, continue on its branch. Otherwise make a branch from `main`.
2. Read every thought in `user/raw/` dated after `Reviewed through:` in `user/state/now.md`. If it says `never`, read them all. If there is nothing new and the owner did not ask for this, stop.
3. Read `user/state/` and the islands they touch. For each theme, look for older thoughts about the same thing.
4. If there is an open issue titled `Check failed`, fix what you can inside `user/` and tell the owner the rest.

## Think

Look for what repeats, what changed since last time, and links between islands. A thought that fits no island is fine: leave it in `user/raw/` and say so.
If the owner is here, talk first. Ask at most three questions, one at a time, and save their answers as a thought.

## Write

Rewrite only the pages that changed, so they read as current. Keep each to about a page. If a thought touches several islands, put it where it matters most and link from the others. Give a person their own page, such as `user/islands/friends/ana.md`, only when the owner asks.

- **How it is now:** a few sentences, close to their words.
- **What I want:** change it only if the owner said so.
- **People:** latest news, what they are thinking about them, links to the thoughts worth rereading.
- **To do** and **Ideas:** add what they mentioned, drop what is done.
- **Turning points:** one dated line per real shift, with a link to the thought. Never remove these. Most reviews add none.

A pattern goes in `user/state/me.md` only when it shows in several thoughts or the owner says it.

## Open the pull request

Title: `review: ` and the main shift in a few words. Description:

- **What I noticed:** a short note to the owner, with one or two of their own lines, quoted and dated
- **Changed** and why, page by page
- **Removed** and why
- **Left in raw:** thoughts that changed nothing
- **Questions**

When it is merged, edit `user/state/now.md` on `main`: remove done to-dos and past reminders, and set `Reviewed through:` to yesterday's date, or to the last date you read if that is earlier. Today's thoughts are read again next time.

## Yearly review

Go island by island through the year's thoughts and turning points, together with the owner. Save the finished review, in their words, as a thought named `YYYY-MM-DD-yearly-review`. Then update `user/state/goals.md` in the pull request and link to it.
