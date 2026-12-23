# How to ask Claude Code about your codebase before you let it change anything

> Companion code for [How to ask Claude Code about your codebase before you let it change anything](https://analyticsmadesimple.com/tutorials/claude-code-talking-to-a-codebase/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Review before you commit

After the edits land, run these two commands to see what changed:

```bash
git status
git diff
```

Ask Claude to explain the diff if you want a guided tour, then distrust the tour until the changed lines actually match it. Look for these warning signs:

---

Full explanation: [How to ask Claude Code about your codebase before you let it change anything](https://analyticsmadesimple.com/tutorials/claude-code-talking-to-a-codebase/)
