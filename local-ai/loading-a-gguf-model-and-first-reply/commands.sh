#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to run your first AI model with llama.cpp (https://analyticsmadesimple.com/tutorials/loading-a-gguf-model-and-first-reply/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Create structured models directory
mkdir -p ~/models
cd ~/models

# Download Qwen3.5 9B, compressed at Q4_K_M (about 5.7 GB)
curl -L -O "https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/resolve/main/Qwen3.5-9B-Q4_K_M.gguf"

# Check the file arrived in full
ls -lh Qwen3.5-9B-Q4_K_M.gguf
