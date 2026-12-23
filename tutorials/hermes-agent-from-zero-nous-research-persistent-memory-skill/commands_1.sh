#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Hermes Agent tutorial: an AI agent that remembers and learns new skills (https://analyticsmadesimple.com/tutorials/hermes-agent-from-zero-nous-research-persistent-memory-skills/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
source ~/.zshrc     # or ~/.bashrc, to reload your shell
hermes setup        # pick a model and settings
hermes              # start chatting
