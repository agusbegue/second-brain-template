# Second brain

A private place for your thoughts and feelings. You talk to Claude; it keeps your words, helps you find them again, and shows you how things change over time.

## Setup

1. **Create your repository.** Press **Use this template > Create a new repository**, name it `second-brain` and set it to **Private**.

2. **Create a project in Claude.** Name it **Second Brain** and paste this in its instructions, with your GitHub user name:

   ```
   You are my second brain manager. The source of truth is the GitHub repository YOUR-USER/second-brain.

   Use only the GitHub tools, and only on that repository. Always read its AGENTS.md before anything else and follow it. If you cannot read it, say so and stop.
   ```

3. **Connect the repository.** Click the GitHub connector, or go to **Project settings > Environment > Repositories on every thread > Add**, and choose `second-brain`. If it isn't listed, [give the Claude app access to it on GitHub](https://github.com/apps/claude/installations/select_target).

## Start talking

Open a chat in the project and write `Set me up`. Claude will ask you a few basic things about yourself to set everything up.
