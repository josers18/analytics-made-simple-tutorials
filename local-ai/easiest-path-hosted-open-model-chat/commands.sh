#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: The easiest way to try open AI models like Llama is a hosted chat website (https://analyticsmadesimple.com/tutorials/easiest-path-hosted-open-model-chat/)
# License: MIT

set -euo pipefail
: "${GROQ_API_KEY:?Set GROQ_API_KEY first}"

# First hosted session. Public toy only.
# Do this in a playground, or (optional) hit the Groq chat API.
# Never paste a live key into Slack, a ticket, or this file.
# In the shell only:
# export GROQ_API_KEY="paste-your-key-here-in-the-terminal"
curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen/qwen3.8-27b",
    "messages": [
      {"role": "user", "content": "Rewrite this public thank-you in nine short lines. Keep aisle 4 and Thursday. Text: Thanks for the warehouse walkthrough. The slotting map on aisle 4 was the piece we needed. Attached is the one-pager. See you Thursday."}
    ]
  }'
