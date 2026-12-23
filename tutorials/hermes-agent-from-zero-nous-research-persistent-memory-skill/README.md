# Hermes Agent tutorial: an AI agent that remembers and learns new skills

> Companion code for [Hermes Agent tutorial: an AI agent that remembers and learns new skills](https://analyticsmadesimple.com/tutorials/hermes-agent-from-zero-nous-research-persistent-memory-skills/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## What this agent does and where it runs

On a Mac or Linux computer, the docs give a one-line installer. Read any install script before you run it, because it changes your computer.

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
source ~/.zshrc     # or ~/.bashrc, to reload your shell
hermes setup        # pick a model and settings
hermes              # start chatting
```

The rest of this post is about the part that makes Hermes different from a plain chat window: what it keeps between conversations.

## When the agent says it saved something, check

The fix is to look at the file yourself.

```bash
cat ~/.hermes/memories/MEMORY.md
cat ~/.hermes/memories/USER.md
ls ~/.hermes/skills/
```

These commands print the agent's two memory files and list its saved skills. Reading the files yourself is how you confirm the agent really saved what it said it saved.

---

Full explanation: [Hermes Agent tutorial: an AI agent that remembers and learns new skills](https://analyticsmadesimple.com/tutorials/hermes-agent-from-zero-nous-research-persistent-memory-skills/)
