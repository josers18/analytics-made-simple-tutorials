# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Joins and merges in plain English (https://analyticsmadesimple.com/tutorials/pandas-joins-and-merges/)
# License: MIT

import pandas as pd

customers = pd.DataFrame(
    {
        "customer_id": [1, 2, 3, 4],
        "name": ["Ada", "Ben", "Cara", "Dee"],
        "segment": ["Pro", "Pro", "Free", "Pro"],
    }
)

orders = pd.DataFrame(
    {
        "order_id": [101, 102, 103, 104, 105],
        "customer_id": [1, 1, 2, 2, 9],
        "amount": [40.0, 15.0, 22.0, 30.0, 99.0],
    }
)

print("customers", len(customers))
print("orders", len(orders))

inner = pd.merge(customers, orders, how="inner", on="customer_id")
print(inner)
print("rows", len(inner))
