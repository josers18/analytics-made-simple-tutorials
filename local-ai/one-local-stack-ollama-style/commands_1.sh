#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to set up one local AI stack with Ollama, from start to finish (https://analyticsmadesimple.com/tutorials/one-local-stack-ollama-style/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# One local stack. Paste in order. Do not open LM Studio this hour.
# Re-check the tag and size on https://ollama.com/library this week (checked October 5, 2026).
# 16 GB RAM example: qwen3.5:9b (about 6.6 GB, Q4_K_M).
# 8 GB RAM: qwen3.5:4b instead (about 3.3 GB). Never pull an untagged 70B default.
ollama --version
ollama pull qwen3.5:9b
ollama list
ollama run qwen3.5:9b "Summarize this public sentence: The warehouse delay was ours."
ollama ps
