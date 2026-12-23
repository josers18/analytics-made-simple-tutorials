# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Synthetic data: when fake data is the ethical choice (https://analyticsmadesimple.com/tutorials/synthetic-data-ethical-choice/)
# License: MIT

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
