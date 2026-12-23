#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use the Grok Build coding agent safely on your project (https://analyticsmadesimple.com/tutorials/grok-build-explore-change-check/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

git status
git diff --stat
git diff exports/csv_writer.py
