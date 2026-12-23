#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to tell who posted an AI model on Hugging Face before you download it (https://analyticsmadesimple.com/tutorials/navigating-hugging-face-hub-accounts-organizations-collections/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Point the cache at a drive with more space
export HF_HOME="/Volumes/BigDrive/huggingface_cache"

# See what is cached and how much space it uses
hf cache list

# Remove a model you no longer need (preview it first with --dry-run)
hf cache rm model/openai-community/gpt2 --dry-run
hf cache rm model/openai-community/gpt2
