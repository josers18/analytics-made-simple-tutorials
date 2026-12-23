#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is Git? A straightforward introduction for analytics work (https://analyticsmadesimple.com/tutorials/what-is-git-a-straightforward-introduction/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

git pull
git checkout -b fix/active-customer-grain
# edit files
git status
git add path/to/file.sql
git commit -m "Fix active customer grain to 90-day payments"
git push -u origin fix/active-customer-grain
# open PR, review, merge
