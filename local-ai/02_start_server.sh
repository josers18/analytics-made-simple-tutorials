#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to share an AI model on your computer with other programs using llama-server (https://analyticsmadesimple.com/tutorials/server-mode-and-talking-to-it-like-an-api-light/)
# License: MIT

set -euo pipefail

# Launch production llama-server microservice
llama-server \
    -m ~/models/Qwen3.5-9B-Q4_K_M.gguf \
    --host 0.0.0.0 \
    --port 8080 \
    -c 8192 \
    -ngl 99 \
    -np 4 \
    --cont-batching \
    -rea off \
    --alias "local-assistant"
