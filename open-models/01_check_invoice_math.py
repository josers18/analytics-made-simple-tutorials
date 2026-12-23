# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: When not to use Kimi: the jobs this AI assistant gets wrong (https://analyticsmadesimple.com/tutorials/when-kimi-is-the-wrong-tool/)
# License: MIT

import json
from decimal import Decimal

# What a model might return after reading an invoice (made up for practice).
# It pulled out the line items correctly, then added them up itself.
model_reply = """{
  "lines": [
    {"item": "Linehaul, Chicago to Dallas", "amount": "1840.00"},
    {"item": "Fuel surcharge", "amount": "312.45"},
    {"item": "Liftgate", "amount": "95.00"},
    {"item": "Detention, 2 hours", "amount": "150.00"}
  ],
  "model_total": "2407.45"
}"""

data = json.loads(model_reply)
exact = sum(Decimal(line["amount"]) for line in data["lines"])
claimed = Decimal(data["model_total"])

print(f"exact total:  {exact}")
print(f"model total:  {claimed}")
print("match" if exact == claimed else f"MISMATCH by {claimed - exact}")
