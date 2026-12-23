# How to start your first coding project with ChatGPT Codex

> Companion code for [How to start your first coding project with ChatGPT Codex](https://analyticsmadesimple.com/tutorials/chatgpt-codex-open-coding-first-project/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Create a branch before you invite edits

Open a terminal next to Codex, or use git habits you already trust, and make a practice branch.

```bash
cd ~/src/notes-sandbox
git status
git checkout -b practice/codex-first-run
```

If the working folder already has uncommitted changes, stop and commit or stash your own work first. Do not let an agent's first session land on top of half-finished personal edits that you cannot separate later.

## Step 4: review the diff, always

After the agent edits, read the change. Look at both the in-app diff and your own git view.

```bash
git status
git diff
```

These two commands list the files the agent changed and then show every changed line. Reading them before you commit is the review step that catches changes you did not ask for.

---

Full explanation: [How to start your first coding project with ChatGPT Codex](https://analyticsmadesimple.com/tutorials/chatgpt-codex-open-coding-first-project/)
