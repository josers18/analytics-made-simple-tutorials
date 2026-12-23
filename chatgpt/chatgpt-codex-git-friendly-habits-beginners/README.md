# Git-friendly habits for beginners

> Companion code for [Git-friendly habits for beginners](https://analyticsmadesimple.com/tutorials/chatgpt-codex-git-friendly-habits-beginners/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)
- [`commands_3.sh`](./commands_3.sh)
- [`commands_4.sh`](./commands_4.sh)
- [`commands_5.sh`](./commands_5.sh)
- [`commands_6.sh`](./commands_6.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Name the work before you open the agent

Pick a branch name that matches the ticket or the one-sentence goal, like these:

```bash
git switch -c fix/checkout-null-guard
git switch -c feat/export-csv-button
git switch -c chore/bump-lint-config
```

If your hosting site already created a branch from the issue, use that one instead of inventing a second name for the same work.

## See what is going on

You will need undo, and agents make that more common, not less. Learn a small kit of commands, and practice on a throwaway repository (the project's folder of code and its history) once so panic is not your first teacher.

```bash
git status
git diff
git diff --stat
git log --oneline -n 10
```

These four git commands show which files changed, the changed lines, a count of changes per file, and the last ten saved commits. Together they tell you where you are before you undo anything, which is why they come first.

## Unstage or discard local work

If you cannot explain the output of those four commands, do not run destructive history commands yet. The warning signs from the review post pair well here, which are unrelated files, deleted tests, secrets, huge rewrites, and suggestions to force-push.

```bash
# Unstage a path (keep file contents)
git restore --staged path/to/file

# Discard uncommitted changes in a path (destructive to working tree)
git restore path/to/file

# Discard everything uncommitted (nuclear; be sure)
git restore .
git clean -fd   # removes untracked files; double-check first
```

When Codex only spoiled two files, restore those two paths instead of reaching for the nuclear options.

## Undo a commit that never left your machine

When Codex only spoiled two files, restore those two paths instead of reaching for the nuclear options.

```bash
# Keep changes staged, remove last commit
git reset --soft HEAD~1

# Keep changes unstaged, remove last commit
git reset HEAD~1

# Throw away last commit and its changes (only if you are sure)
git reset --hard HEAD~1
```

The `--hard` option deletes work, while the soft and default options keep your edits so you can recommit cleanly. When in doubt, try soft first.

## Undo something already pushed (shared branch)

Prefer a reverse commit, which future readers of the history can see:

```bash
git revert HEAD
# or revert a specific SHA
git revert abc1234
git push
```

A revert adds to the history, which is a feature on shared branches. Force-pushing to pretend the bad commit never existed is how teammates’ copies drift apart and incident notes get fuzzy.

## Worked mini-example: one bug, one branch, two commits

After review, you stage and commit in two steps:

```bash
git add tests/test_cart.py
git commit -m "$(cat <<'EOF'
Add failing test for empty cart item count

Empty carts should report zero items. Captures the current throw
so the fix is locked in.

Refs: SHOP-441
EOF
)"

git add src/cart.py
git commit -m "$(cat <<'EOF'
Return zero items when cart list is missing

Guard get_item_count before iterating. Keeps existing behavior for
non-empty carts. Tests green locally.

Refs: SHOP-441
EOF
)"

git push -u origin fix/empty-cart-count
# open PR, paste verification notes, wait for CI
```

Notice what you did not do. You did not commit on `main`, save one vague “fix cart” blob, force-push after rewriting, or merge before reading the diff. The agent wrote the code, and you wrote a history that a teammate can trust.

---

Full explanation: [Git-friendly habits for beginners](https://analyticsmadesimple.com/tutorials/chatgpt-codex-git-friendly-habits-beginners/)
