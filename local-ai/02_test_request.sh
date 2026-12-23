#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to share an AI model on your computer with other programs using llama-server (https://analyticsmadesimple.com/tutorials/server-mode-and-talking-to-it-like-an-api-light/)
# License: MIT

set -euo pipefail

# Test the OpenAI-compatible chat completions endpoint
curl http://localhost:8080/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
        "model": "local-assistant",
        "messages": [
            {"role": "system", "content": "You are a concise data analyst."},
            {"role": "user", "content": "In two sentences, why does an AI model server handle several requests at once instead of one after another?"}
        ],
        "temperature": 0.2,
        "max_tokens": 150
    }'
