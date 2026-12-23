# Privacy when pasting data into chat tools

> Companion code for [Privacy when pasting data into chat tools](https://analyticsmadesimple.com/tutorials/privacy-when-pasting-data-into-chat-tools/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Worked example: invent a tiny orders sample

You can generate those rows in a notebook without ever touching a production extract:

```python
import pandas as pd

orders = pd.DataFrame(
    [
        {"order_id": "o-1001", "customer_id": "c-9", "order_date": "2026-03-01",
         "amount": 40.00, "status": "paid", "region": "east"},
        {"order_id": "o-1002", "customer_id": "c-9", "order_date": "2026-03-02",
         "amount": -40.00, "status": "refunded", "region": "east"},
        {"order_id": "o-1003", "customer_id": "c-12", "order_date": "2026-03-03",
         "amount": 15.50, "status": "paid", "region": "west"},
        {"order_id": "o-1004", "customer_id": "c-15", "order_date": "2026-03-03",
         "amount": 0.00, "status": "paid", "region": "west"},
    ]
)

# Sanity: refunds present, grain is order_id
assert orders["order_id"].is_unique
print(orders.to_csv(index=False))
```

This builds a tiny made-up orders table in Python, with a refund, a zero-amount order, and two regions. A small fake table like this lets you test your logic and share examples without ever touching real customer data.

---

Full explanation: [Privacy when pasting data into chat tools](https://analyticsmadesimple.com/tutorials/privacy-when-pasting-data-into-chat-tools/)
