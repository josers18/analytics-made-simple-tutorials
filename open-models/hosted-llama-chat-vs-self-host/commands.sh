#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Should you use hosted Llama or run it yourself? (https://analyticsmadesimple.com/tutorials/hosted-llama-chat-vs-self-host/)
# License: MIT

set -euo pipefail
: "${OPENROUTER_API_KEY:?Set OPENROUTER_API_KEY first}"

curl -s https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "meta-llama/llama-4-scout",
    "provider": {"order": ["deepinfra"], "allow_fallbacks": false},
    "messages": [
      {"role": "user", "content": "Return one JSON object with sku and shelf_title. Input: SKU-1044, Blue mug 12oz, case of 6."}
    ],
    "max_tokens": 200
  }'
