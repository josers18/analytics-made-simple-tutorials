# How to decide which tools and skills to add to Grok Build, xAI's coding agent

> Companion code for [How to decide which tools and skills to add to Grok Build, xAI's coding agent](https://analyticsmadesimple.com/tutorials/grok-build-tools-skills-workflows/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## The model versus the tooling around it

Run this before you add anything:

```bash
cd ~/sandbox/warehouse-export-toy
grok inspect
```

The `inspect` command works like an x-ray. It lists every config source, instruction file, skill, plugin, hook, and MCP server, along with where each one came from. If it already shows a browser plugin that you never installed in this folder, you inherited it from somewhere else, so find out why it is there before you start the TUI.

---

Full explanation: [How to decide which tools and skills to add to Grok Build, xAI's coding agent](https://analyticsmadesimple.com/tutorials/grok-build-tools-skills-workflows/)
