# How to review and undo Grok Build's code changes safely

> Companion code for [How to review and undo Grok Build's code changes safely](https://analyticsmadesimple.com/tutorials/grok-build-review-rollback-safety/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)
- [`commands_3.sh`](./commands_3.sh)
- [`commands_4.sh`](./commands_4.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## How review fits the loop

Open the diff yourself. The summary the agent prints is its own description of the patch, while `git status` and `git diff` show the patch itself.

```bash
git status
git diff
git diff --stat
```

Stop if you see any of the following, even when the main change looks right.

## Rollback is git

Before a session that might edit more than one file, save a restore point:

```bash
git status
git add -A
git commit -m "pre-agent restore point"
```

If you cannot commit because you have unfinished work you do not want in history, stash it or make a branch instead. The point is a named place you can return to. After the agent runs, look at what changed and undo what you do not want:

```bash
git status
git diff --stat
git restore exports/csv_writer.py
git restore .
```

`git restore path` throws away uncommitted edits on that one path, and `git restore .` throws them away across the whole folder. Use the narrow form first and keep the wide form for “this session is junk.” Neither form restores a file that git never tracked, which is why `.env.staging` died. `git status` never listed it as a tracked change, and the file simply vanished from disk.

If you already committed a bad agent patch, use these two commands:

```bash
git log --oneline -5
git revert HEAD
```

Revert if the commit already left your laptop, because it adds a new commit that cancels the bad one. Reset only if you know the commit is local and you are allowed to rewrite history. Do not reset a shared branch because an agent made a mess, since revert is the choice that is safe for teammates.

---

Full explanation: [How to review and undo Grok Build's code changes safely](https://analyticsmadesimple.com/tutorials/grok-build-review-rollback-safety/)
