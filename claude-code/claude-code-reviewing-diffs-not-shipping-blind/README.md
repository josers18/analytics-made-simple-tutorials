# How to review Claude Code's changes before you ship them

> Companion code for [How to review Claude Code's changes before you ship them](https://analyticsmadesimple.com/tutorials/claude-code-reviewing-diffs-not-shipping-blind/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)
- [`commands_3.sh`](./commands_3.sh)
- [`commands_4.sh`](./commands_4.sh)
- [`commands_5.sh`](./commands_5.sh)
- [`commands_6.sh`](./commands_6.sh)
- [`commands_7.sh`](./commands_7.sh)
- [`commands_8.sh`](./commands_8.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Step 1: read the diff

These git views are worth running yourself, because the agent's paraphrase is not evidence.

```bash
# What changed?
git status

# File list + short stats
git diff --stat

# Full unstaged patch
git diff

# Staged only
git diff --cached

# Against main (adjust branch name)
git diff main...HEAD
```

These git commands show the changes from different angles: which files changed, how much in each, the full changes not yet staged, the changes staged for the next commit, and everything that differs from the main branch. Run them yourself so you review the real changes, not the agent's description of them.

## Step 2: run the tests that matter

"The agent said tests passed" is only a rumor until you run them in your own shell or see the automated checks (known as CI) pass on the pull request. Use the project's documented commands from `CLAUDE.md`, the README (the project's main instructions file), or the package scripts. If the project has a fast suite and a slow suite, run the fast one always, and run the slow one when the change touches risky areas like login, payments, data migrations, or shared libraries.

```bash
# Examples only. Use your repo’s real scripts.
npm test
npm run typecheck
npm run lint

# Or
pytest -q
go test ./...
cargo test
```

If tests fail, fix the problem or roll the change back, and do not "commit green later." If tests pass but you never understood them, you still have not reviewed the logic. Tests reduce risk, but they do not replace reading the login change.

## Step 3: check for secrets

Search the diff for keys, access codes, connection strings, private URLs, and samples of customer data. Agents sometimes invent placeholders that look real, or paste values from local environment files into source code. Both are bad, because a placeholder that looks real confuses the next human and a real secret in git is an incident.

```bash
# Crude but useful smell search on the patch
git diff | rg -i 'api[_-]?key|secret|password|token|BEGIN (RSA |OPENSSH )?PRIVATE|AKIA[0-9A-Z]{16}'

# Also check newly added files
git status --short
```

If something secret landed in your working folder, remove it before you commit. If it already reached a shared branch, follow your security process: change the secret, and scrub history only with people who know what they are doing. Do not casually rewrite shared history by yourself at the end of a long day.

## Step 5: a human makes the commit

You, or a teammate who owns the code, write the commit message and decide what lands. Let Claude draft a message if you like, then edit it until it is true. "Assorted improvements" is not a message, but "Fix archived-account filter in dashboard query; add regression test" is. (A regression test checks that an old bug stays fixed.)

```bash
git add path/to/relevant/files
git commit -m "Fix archived-account filter in dashboard query"

# Push a feature branch, not necessarily main
git push -u origin fix/archived-filter
```

The default habit is a feature branch plus a pull request. Pushing straight to main is a team policy decision and not something a permission prompt should settle. The next post in this series covers team rails, and for now you can assume you still own the commit button.

## Discard uncommitted edits, which is usually safest

If Claude edited files and you have not committed yet, you can throw away the changes for one file or for the whole working folder.

```bash
# Throw away unstaged edits to one file (modern git)
git restore path/to/file.ts

# Throw away all unstaged edits in the working tree
git restore .

# Unstage without discarding contents
git restore --staged path/to/file.ts

# Older equivalent people still use
git checkout -- path/to/file.ts
```

`git restore` is the clearer modern command for "make the working folder match the last commit (or another source)." The older `git checkout -- file` still works in many setups, but older docs used it for two different jobs, switching branches and restoring files. Prefer `restore` when your git version supports it. The official references are [git-restore](https://git-scm.com/docs/git-restore) and [git-checkout](https://git-scm.com/docs/git-checkout).

## Undo a local commit carefully

If you committed only on your own machine and have not pushed, or only pushed to a personal branch that you fully control, you can move the branch pointer back.

```bash
# Soft: undo commit, keep all changes staged
git reset --soft HEAD~1

# Mixed (default): undo commit, keep changes unstaged
git reset HEAD~1

# Hard: undo commit AND discard those changes (destructive)
git reset --hard HEAD~1
```

The `--hard` option is a shredder for uncommitted work and reset commits, so use it only when you are sure you want the agent's work gone. Prefer `--soft` or the default mixed mode when you still want to salvage pieces. The official reference is [git-reset](https://git-scm.com/docs/git-reset).

## Force-push is dangerous

If Claude suggests force-pushing to "clean up" a bad commit on `main`, treat that as a red flag and stop. A reverse commit or a new fix commit is safer, and a controlled reset is fine only if your team's process allows it and you know who else has the branch.

```bash
# Safer pattern for a bad commit already on a shared branch:
# add a reverse commit instead of rewriting history
git revert HEAD
git push
```

If the agent keeps offering to rewrite history, restate the policy in the chat and in CLAUDE.md with a line like "Never force-push shared branches. Prefer revert. Ask before any history rewrite." A rule written in the file carries into every later session.

## A worked example: the "small filter fix"

The recovery path keeps the good files and drops the rest of the agent's surprises.

```bash
# Keep the good files, drop the rest of the agent’s surprise
git restore src/utils/format.ts src/utils/dates.ts package.json tests/legacy/dashboard.spec.js

# Inspect remaining diff carefully
git diff

# Run tests
npm test -- src/dashboard/query.test.ts

# Commit only the intentional paths
git add src/dashboard/query.ts src/dashboard/query.test.ts
git commit -m "Respect includeArchived in dashboard query"
```

Then tell Claude what you did and why, so the next turn does not apply the junk again.

---

Full explanation: [How to review Claude Code's changes before you ship them](https://analyticsmadesimple.com/tutorials/claude-code-reviewing-diffs-not-shipping-blind/)
