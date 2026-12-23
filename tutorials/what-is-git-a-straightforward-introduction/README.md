# What is Git? A straightforward introduction for analytics work

> Companion code for [What is Git? A straightforward introduction for analytics work](https://analyticsmadesimple.com/tutorials/what-is-git-a-straightforward-introduction/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Basic loop

A branch is a movable label pointing at a line of commits. Create a branch for a change, commit there, open a pull/merge request, get review, then merge into main. This keeps experiments from breaking the default line everyone ships from.

```bash
git pull
git checkout -b fix/active-customer-grain
# edit files
git status
git add path/to/file.sql
git commit -m "Fix active customer grain to 90-day payments"
git push -u origin fix/active-customer-grain
# open PR, review, merge
```

---

Full explanation: [What is Git? A straightforward introduction for analytics work](https://analyticsmadesimple.com/tutorials/what-is-git-a-straightforward-introduction/)
