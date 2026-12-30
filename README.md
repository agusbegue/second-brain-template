# Second brain

A private place to put down what you think and feel, find it again, and see how it changes. You talk to Claude; it saves your words and, when you want, looks back at them with you.

Your life is organized in **islands**: the parts you value, such as love, family, friends or work. The idea comes from the film *Inside Out*.

## Set up

You need a GitHub account and a personal Claude account; the free plans are enough. It takes about 15 minutes on a computer. Afterwards it also works in the Claude phone app.

1. **Create your repository.** On this page, press **Use this template > Create a new repository**. Name it `second-brain` and choose **Private**. Do not use Fork: a fork of a public repository is always public.

2. **Create a project in Claude** called Second brain. Paste this in its instructions, with your GitHub user name:

   ```
   You are my second brain manager. The source of truth is the GitHub repository YOUR-USER/second-brain.
   Use only the GitHub tools, and only on that repository.
   Always read its AGENTS.md before anything else and follow it. If you cannot read it, say so and stop.
   ```

3. **Connect GitHub to Claude.** Open **Customize > Connectors** and add a custom connector. Name: `GitHub`. Address: `https://api.githubcopilot.com/mcp/`. Sign in, and when GitHub asks which repositories, choose **only** `second-brain`. Do not use the GitHub option built into Claude: it can only read.

4. **Start.** Open a chat in the project, check that the GitHub connector is on, and write `Set me up`. Claude explains what it can do and creates your first pages with you.

Two extras, for later:

- **Reminders on your phone:** install the GitHub app and allow notifications. Without it, they arrive by email.
- **More safety:** in the connector's settings, block the tool `delete_file`.

If Claude cannot find the repository, open GitHub > **Settings > Applications** and check that the Claude connector has access to `second-brain`.

## Use

- **Any time:** say or paste what is on your mind.
- **When you feel like it:** "Let's do a review." It reads what is new, talks with you, and proposes changes to your pages. They change only when you say "merge".
- **Look back:** "What was I thinking about work in March?"
- **Reminders:** "Remind me tomorrow at 9 to call Ana." GitHub checks once an hour and notifies you by email, or on your phone if you have the GitHub app.

## Good to know

- **Your thoughts are only added,** never edited or deleted.
- **Who can read this:** you, anyone you invite to the repository, and Claude when you talk to it. Do not use a work account for any of them, because your company manages those.
- **To get the latest improvements,** open the **Actions** tab of your repository, choose **Update from template**, and press **Run workflow**. It brings new rules and skills, and does not touch your thoughts or pages.
- **To change how it works,** edit the files on your computer and start the commit message with `me:`. An update replaces those edits.

| | |
|---|---|
| `raw/` | Your words, by date |
| `state/` | Now, goals for the year, what you know about yourself |
| `islands/` | One page for each part of your life |
| `AGENTS.md` | What Claude reads to know how to behave |
| `.claude/skills/` | Steps for setup, reviews and reminders |
| `.github/` | The hourly reminders, the check on the rules, and the update button |
