#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to check the tests ChatGPT Codex writes before you accept a fix (https://analyticsmadesimple.com/tutorials/chatgpt-codex-review-tests-green-checkmarks/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Which test files changed, and by how much?
git diff --stat -- tests/

# Show removed or added lines that check answers or skip tests
git diff -- tests/ | grep -nE '^[-+].*(assert|expect|skip|xfail|only)'
