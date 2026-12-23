#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to set up one local AI stack with Ollama, from start to finish (https://analyticsmadesimple.com/tutorials/one-local-stack-ollama-style/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Expect one healthy local server, not a cloud id.
curl -s http://127.0.0.1:11434/api/tags
ollama ps
# Optional, macOS / Linux: who owns 11434, 1234, 8080
lsof -nP -iTCP:11434 -sTCP:LISTEN
lsof -nP -iTCP:1234 -sTCP:LISTEN
lsof -nP -iTCP:8080 -sTCP:LISTEN
