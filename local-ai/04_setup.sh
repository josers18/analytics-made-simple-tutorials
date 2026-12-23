#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to connect LlamaIndex to a local Ollama model or a hosted AI service (https://analyticsmadesimple.com/tutorials/connecting-local-model-vs-hosted-api-llamaindex/)
# License: MIT

set -euo pipefail

# Install Ollama and pull the required open models
ollama pull qwen3.5:9b
ollama pull nomic-embed-text

# Install the LlamaIndex Ollama integration packages
pip install llama-index-core llama-index-readers-file llama-index-llms-ollama llama-index-embeddings-ollama
