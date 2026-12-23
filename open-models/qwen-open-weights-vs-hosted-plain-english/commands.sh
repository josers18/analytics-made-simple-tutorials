#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Should you download Qwen or use Alibaba's hosted service? (https://analyticsmadesimple.com/tutorials/qwen-open-weights-vs-hosted-plain-english/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Start a private server that speaks the OpenAI format
vllm serve Qwen/Qwen3.8-27B \
    --port 8000 \
    --max-model-len 32768 \
    --reasoning-parser qwen3

# Send it one test request
curl http://localhost:8000/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
        "model": "Qwen/Qwen3.8-27B",
        "messages": [
            {"role": "system", "content": "You are a precise customs manifest parser."},
            {"role": "user", "content": "Extract harmonized tariff codes from container bill #98421."}
        ],
        "temperature": 0.1
    }'
