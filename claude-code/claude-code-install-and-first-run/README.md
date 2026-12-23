# How to install Claude Code and run it for the first time

> Companion code for [How to install Claude Code and run it for the first time](https://analyticsmadesimple.com/tutorials/claude-code-install-and-first-run/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)
- [`commands_3.sh`](./commands_3.sh)
- [`commands_4.sh`](./commands_4.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Verify the install, open a project, and log in

Start inside a real project directory, not your home folder full of screenshots:

```bash
cd /path/to/your/project
claude
```

These lines move into your project folder and start Claude Code there. Starting inside the project matters, because Claude Code can read and change files in the folder you start it from.

## 1. Confirm you are in the right folder

In the shell, before `claude`:

```bash
pwd
ls
```

You want to see the project's real root: package manifests, a README file (README means the short setup notes at the top of most projects), a `.git` folder, not a nested `node_modules` folder or a random Downloads subfolder. Being in the wrong working directory is the most expensive "Claude is dumb" false alarm there is.

## 4. Review before commit

Do not outsource the commit message and disappear. Ask Claude what changed if you want, then look for yourself:

```bash
git status
git diff
```

These two commands list the files Claude changed and show each changed line. Read them yourself before you commit, so you know exactly what goes into the change.

## A worked example: first evening on a sample app

Imagine you cloned a small public Node API called `notes-api` into `~/src/notes-api`. You have a Pro subscription, and you pick native install on macOS.

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
cd ~/src/notes-api
claude
```

Login completes in the browser. Back in the terminal you type `what does this project do?` Claude summarizes: an Express server, SQLite for notes, and tests using a runner you haven't installed yet. It points at `src/index.js` and `package.json`. You open both, and the summary matches.

---

Full explanation: [How to install Claude Code and run it for the first time](https://analyticsmadesimple.com/tutorials/claude-code-install-and-first-run/)
