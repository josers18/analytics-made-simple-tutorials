# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Privacy when pasting data into chat tools (https://analyticsmadesimple.com/tutorials/privacy-when-pasting-data-into-chat-tools/)
# License: MIT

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
