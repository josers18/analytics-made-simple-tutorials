#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Can a small business use Mistral 5 Nano and Flash instead of a paid AI model? (https://analyticsmadesimple.com/tutorials/mistral-5-nano-flash-small-business-open-model/)
# License: MIT

set -euo pipefail
: "${MISTRAL_API_KEY:?Set MISTRAL_API_KEY first}"

curl https://api.mistral.ai/v1/chat/completions \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistral-5-nano",
    "messages": [
      {"role": "user",
       "content": "From the invoice below, return one line: supplier | invoice date | total. Invoice: ..."}
    ]
  }'
