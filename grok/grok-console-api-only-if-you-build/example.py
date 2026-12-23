# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Should you use the Grok API? Only if you are building an app (https://analyticsmadesimple.com/tutorials/grok-console-api-only-if-you-build/)
# License: MIT

import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input="One row is one shipment. Columns: ship_date, units, region. Write a one-sentence grain definition a new analyst can paste into a README.",
)

print(response.output_text)
