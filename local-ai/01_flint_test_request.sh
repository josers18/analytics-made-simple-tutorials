#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is Flint? A free AI coding model you can run on your own computer (https://analyticsmadesimple.com/tutorials/what-is-flint-recursive-free-coding-model-run-locally/)
# License: MIT

set -euo pipefail

curl http://127.0.0.1:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "flint:40b-a2b-qat-int4",
       "messages": [{"role": "user", "content": "Reply with one short sentence."}],
       "max_tokens": 4096}'
