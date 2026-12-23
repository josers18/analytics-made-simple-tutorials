#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How do you save and share an AI model after fine-tuning it? (https://analyticsmadesimple.com/tutorials/exporting-and-deployment-gguf-ollama-vllm-hugging-face/)
# License: MIT

set -euo pipefail

ollama create my-model -f Modelfile
ollama run my-model "Summarize this paragraph in one sentence: ..."
