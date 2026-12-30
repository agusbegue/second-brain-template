# Second brain

A private place to put down what you think and feel, find it again, and see how it changes. You talk to Claude; it saves your words and, when you want, looks back at them with you.

Your life is organized in **islands**: the parts you value, such as love, family, friends or work. The idea comes from the film *Inside Out*.

## Set up

You need a GitHub account and a Claude account. It takes about 15 minutes, on a computer.

1. **Make your copy.** On this page, press **Use this template > Create a new repository**. Name it `second-brain` and choose **Private**. Do not use Fork: a fork of a public repository is always public.
2. **Connect Claude to it.** In Claude, open **Customize > Connectors**, add a custom connector named `GitHub`, and use the address `https://api.githubcopilot.com/mcp/`. When GitHub asks which repositories, choose **only** your `second-brain`.
3. **Create a project** in Claude called Second brain. Paste this in its instructions, with your GitHub user name:

   ```
   My second brain is the GitHub repository YOUR-USER/second-brain. Use the GitHub connector, and only that repository.
   At the start of each chat, read AGENTS.md there and follow it. If you cannot read it, tell me and do not pretend to save anything.
   When I share a thought, save it first, then talk with me about it if I want to.
   ```
4. **Start a chat in that project**, turn on the GitHub connector, and write: `Set me up`.

Claude asks about your islands and creates your first pages. After that it also works from your phone: open the project and talk.

## Use

- **Any time:** say or paste what is on your mind.
- **When you feel like it:** "Let's do a review." Claude reads what is new, talks with you, and proposes changes to your pages. Nothing changes until you say "merge".
- **Look back:** "What was I thinking about work in March?"
- **Reminders:** "Remind me tomorrow at 9 to call Ana." GitHub checks once an hour and notifies you by email, or on your phone if you have the GitHub app.

## Good to know

- **Your thoughts are never edited or deleted** by Claude, only added.
- **Who can read this:** you, anyone you invite to the repository, and Claude when you talk to it. Do not use a work Claude or GitHub account for it, because your company manages those.
- **To change how it works**, edit the files on your computer and start the commit message with `me:`.

| | |
|---|---|
| `raw/` | Your words, by date |
| `state/` | Now, goals for the year, what you know about yourself |
| `islands/` | One page for each part of your life |
| `AGENTS.md` | What Claude reads to know how to behave |
| `.claude/skills/` | Steps for setup, reviews and reminders |
| `.github/` | The hourly reminder job and a check on the rules |
