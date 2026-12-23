#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to run an AI chatbot on your laptop with a free desktop app (https://analyticsmadesimple.com/tutorials/friendly-desktop-runners-from-zero/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Shape only. Confirm the tag on https://ollama.com/search.
# Pick a small LOCAL model. Skip anything labeled cloud.
ollama --version
# If this tag 404s, take the current small local model from the library.
ollama pull qwen3.5:4b
ollama list
# A NAME ending in :cloud means the prompt leaves your computer.
ollama run qwen3.5:4b
# >>> Summarize this public sentence: The warehouse delay was ours.
# >>> /bye
