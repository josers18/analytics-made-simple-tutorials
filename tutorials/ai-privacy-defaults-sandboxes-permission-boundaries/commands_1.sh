#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to keep an AI agent from touching your real files and passwords (https://analyticsmadesimple.com/tutorials/ai-privacy-defaults-sandboxes-permission-boundaries/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Create an isolated sandbox branch and worktree directory:
$ git worktree add ../agent-sandbox-refactor -b agent/payment-refactor

# Point your agent strictly to the isolated worktree:
$ cd ../agent-sandbox-refactor && claude

# Review the clean diff before merging back to main:
$ git diff main..agent/payment-refactor
