# Synthetic data: when fake data is the ethical choice

> Companion code for [Synthetic data: when fake data is the ethical choice](https://analyticsmadesimple.com/tutorials/synthetic-data-ethical-choice/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Keep generators in version control

Here is a tiny sketch, for illustration only.

```python
import random
from datetime import date, timedelta

random.seed(42)
statuses = ["paid", "paid", "paid", "refunded", "pending"]

def fake_orders(n=1000, start=date(2025, 1, 1)):
    rows = []
    for i in range(1, n + 1):
        order_day = start + timedelta(days=random.randint(0, 180))
        amount = round(max(1.0, random.gauss(48.0, 20.0)), 2)
        rows.append({
            "order_id": i,
            "customer_id": random.randint(1, 200),
            "order_date": order_day.isoformat(),
            "amount_usd": amount,
            "status": random.choice(statuses),
        })
    return rows
```

That is enough for a workshop on grouping and refund filters. It is not enough to claim "this matches our market," so put that sentence in a short readme file next to the script.

---

Full explanation: [Synthetic data: when fake data is the ethical choice](https://analyticsmadesimple.com/tutorials/synthetic-data-ethical-choice/)
