#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to add a ChatGPT-style chat window to llama.cpp with Open WebUI (https://analyticsmadesimple.com/tutorials/frontends-that-wrap-llama-cpp/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Start Open WebUI in detached background mode
docker compose up -d

# Inspect container startup logs
docker compose logs -f open-webui
