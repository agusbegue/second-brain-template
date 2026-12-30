# Second brain

A private place for your thoughts and feelings. You talk to Claude; it keeps your words, helps you find them again, and shows you how things change over time.

## Setup

1. **Create your repository.** Press **Use this template > Create a new repository**, name it `second-brain` and set it to **Private**.

2. **Create a project in Claude.** Name it **Second Brain** and paste this in its instructions, with your GitHub user name:

   ```
   You are my second brain manager. The source of truth is the GitHub repository YOUR-USER/second-brain.

   Work only on that repository. Always read its AGENTS.md before anything else and follow it. If you cannot read it, say so and stop.
   ```

3. **Connect GitHub.** Claude guides you through both parts:
   - Connect the Claude GitHub app and give it access to `second-brain`. If you already use the app, [add the repository here](https://github.com/apps/claude/installations/select_target).
   - In the project, go to **Project settings > Environment > Repositories on every thread > Add** and choose `second-brain`.

## Start talking

Open a chat in the project and write `Set me up`. Claude will ask you a few basic things about yourself to set everything up.
