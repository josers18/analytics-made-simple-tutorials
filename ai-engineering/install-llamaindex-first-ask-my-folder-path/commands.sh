#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to install LlamaIndex and build a script that answers questions about your files (https://analyticsmadesimple.com/tutorials/install-llamaindex-first-ask-my-folder-path/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# 1. Create and activate an isolated Python virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install the lightweight core framework
pip install llama-index-core

# 3. Install the local file readers (supports TXT, PDF, DOCX, CSV)
pip install llama-index-readers-file

# 4. Install the LLM and embedding integration packages
pip install llama-index-llms-openai llama-index-embeddings-openai
