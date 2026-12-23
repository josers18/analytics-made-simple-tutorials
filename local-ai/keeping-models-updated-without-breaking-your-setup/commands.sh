#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to keep local AI models updated without breaking your setup (https://analyticsmadesimple.com/tutorials/keeping-models-updated-without-breaking-your-setup/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Remove unneeded model tag and free underlying layer blobs
ollama rm qwen3.5:27b
ollama rm deepseek-r1:14b

# Verify disk space reclamation
du -sh ~/.ollama/models
