#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use open AI models through Groq, Together, and Fireworks (https://analyticsmadesimple.com/tutorials/open-model-chat-apis-groq-together-fireworks/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Toy call only. Public sentence. No vendor FAQs.
# Copy the model id from Groq’s list this week; names move.
export GROQ_API_KEY="$API_KEY"

curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-oss-20b",
    "max_tokens": 64,
    "messages": [
      {"role": "user", "content": "Reply with one sentence: the warehouse delay was ours."}
    ]
  }'
