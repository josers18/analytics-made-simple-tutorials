#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How do you save and share an AI model after fine-tuning it? (https://analyticsmadesimple.com/tutorials/exporting-and-deployment-gguf-ollama-vllm-hugging-face/)
# License: MIT

set -euo pipefail

pip install vllm
vllm serve ./export/merged_16bit \
  --served-model-name my-model \
  --port 8000 \
  --max-model-len 4096
