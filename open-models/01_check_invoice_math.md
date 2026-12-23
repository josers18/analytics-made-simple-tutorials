# When not to use Kimi: the jobs this AI assistant gets wrong

> Companion code for [When not to use Kimi: the jobs this AI assistant gets wrong](https://analyticsmadesimple.com/tutorials/when-kimi-is-the-wrong-tool/) on Analytics Made Simple.

## Files
- [`01_check_invoice_math.py`](./01_check_invoice_math.py)

## How to run

`python3 01_check_invoice_math.py`

## Why is Kimi the wrong tool for exact math?

The fix is to split the job in two. Let Kimi do the reading: pull each line item and amount out of the document and return them as JSON, a plain-text format for structured data. Then let ordinary code do the adding. The script below shows the pattern with a made-up invoice and a model reply whose total is slightly off. It needs only Python.

```python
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
```

Running it prints:

Output shown in the post:

```text
exact total:  2397.45
model total:  2407.45
MISMATCH by 10.00
```

---

Full explanation: [When not to use Kimi: the jobs this AI assistant gets wrong](https://analyticsmadesimple.com/tutorials/when-kimi-is-the-wrong-tool/)
