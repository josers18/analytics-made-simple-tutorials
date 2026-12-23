#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Should you use the Grok API? Only if you are building an app (https://analyticsmadesimple.com/tutorials/grok-console-api-only-if-you-build/)
# License: MIT

set -euo pipefail
: "${XAI_API_KEY:?Set XAI_API_KEY first}"

curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "One row is one shipment. Columns: ship_date, units, region. Write a one-sentence grain definition a new analyst can paste into a README."
  }'
