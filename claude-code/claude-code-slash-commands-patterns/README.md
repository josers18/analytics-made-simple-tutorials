# How to use slash commands in Claude Code

> Companion code for [How to use slash commands in Claude Code](https://analyticsmadesimple.com/tutorials/claude-code-slash-commands-patterns/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)
- [`commands_3.sh`](./commands_3.sh)
- [`commands_4.sh`](./commands_4.sh)
- [`commands_5.sh`](./commands_5.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## claude: interactive session

From a project directory:

```bash
cd ~/work/my-app
claude
```

You get an interactive session tied to that working folder, and you can also start with a first prompt:

## claude -c: continue the most recent chat here

`claude -c`, whose long form is `--continue`, loads the most recent conversation for the current folder. Depending on product rules, that can include sessions that were given extra folder access. Use it when you stepped away for coffee and the terminal closed but the work is on the same branch and the same problem.

```bash
cd ~/work/my-app
claude -c
```

Continue does not travel across unrelated folders. If you `cd` into a different project and run `-c`, you continue that other project’s latest session and not the one you meant. The folder you are in is part of the deal.

## claude -p: one-shot print mode

`claude -p`, which the docs also call print mode or non-interactive mode, runs one query and exits. It suits scripts, quick questions that do not need a chat window, automated checks that run on every code change (often called continuous integration, or CI), and pipes that feed one program’s output into another.

```bash
claude -p "In one short paragraph, what does this repo's main package export?"

cat error.log | claude -p "Explain the most likely root cause in plain English."
```

One-shot mode does not replace multi-file changes that need back-and-forth permissions. It is a power tool for bounded questions and automation. If you find yourself chaining twenty `-p` calls to imitate a conversation, stop and open interactive mode.

## Worked mini-session: same bug, three shell patterns

**Morning open (interactive):**

```bash
cd ~/work/billing-service
claude
# then, in the session:
# "Read tests/test_billing.py and the code it covers. List three plausible causes of flakiness. Do not edit yet."
```

You explore and approve a few file reads. Then the standup interrupts you, so you exit.

**After standup (continue):**

```bash
cd ~/work/billing-service
claude -c
# "Continue from the flakiness list. Add a failing reproduction if you can find one. Still no production deploy."
```

**Later, for a scripted summary to paste into Slack (one-shot):**

---

Full explanation: [How to use slash commands in Claude Code](https://analyticsmadesimple.com/tutorials/claude-code-slash-commands-patterns/)
