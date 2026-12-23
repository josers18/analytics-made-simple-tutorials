#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to review and undo Grok Build's code changes safely (https://analyticsmadesimple.com/tutorials/grok-build-review-rollback-safety/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

git status
git diff --stat
git restore exports/csv_writer.py
git restore .
