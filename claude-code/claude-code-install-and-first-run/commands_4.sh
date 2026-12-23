#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to install Claude Code and run it for the first time (https://analyticsmadesimple.com/tutorials/claude-code-install-and-first-run/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

curl -fsSL https://claude.ai/install.sh | bash
claude --version
cd ~/src/notes-api
claude
