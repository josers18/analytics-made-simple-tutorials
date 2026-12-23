#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to check the tests ChatGPT Codex writes before you accept a fix (https://analyticsmadesimple.com/tutorials/chatgpt-codex-review-tests-green-checkmarks/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Set the fixed code aside, keep the new test file as it is
git stash push -- src/reports/totals.py

# Run only the new test. It should FAIL now.
pytest tests/test_totals.py -q

# Bring the fix back and run it again. It should pass.
git stash pop
pytest tests/test_totals.py -q
