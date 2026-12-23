# How to explore a code project safely with ChatGPT Codex before changing it

> Companion code for [How to explore a code project safely with ChatGPT Codex before changing it](https://analyticsmadesimple.com/tutorials/chatgpt-codex-exploring-repo-safely/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Before you type: make a branch and fence the workspace

Exploring is safer on a clean branch, which is a separate line of work in git that keeps experiments away from the main copy. It also helps to have a clear mental fence around what the agent may touch.

```bash
cd ~/src/notes-sandbox
git status
git checkout -b explore/onboarding-map
```

If the working folder already holds your half-finished work, stop and commit or stash it first. Human and agent edits mixed into one unreadable pile make review impossible.

---

Full explanation: [How to explore a code project safely with ChatGPT Codex before changing it](https://analyticsmadesimple.com/tutorials/chatgpt-codex-exploring-repo-safely/)
