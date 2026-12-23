# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Pandas DataFrames explained: rows, columns, and column types (https://analyticsmadesimple.com/tutorials/dataframes-as-tables/)
# License: MIT

import pandas as pd

path = "hello_orders_messy_headers.csv"
orders = pd.read_csv(path)

print("=== head ===")
print(orders.head())

print("=== shape ===")
print(orders.shape)

print("=== columns ===")
print(orders.columns.tolist())

print("=== dtypes ===")
print(orders.dtypes)

print("=== info ===")
orders.info()

orders = orders.rename(
    columns={
        "Order ID": "order_id",
        "Region Name": "region",
        "Revenue USD": "revenue_usd",
    }
)

print("=== after rename ===")
print(orders.head())
print(orders.dtypes)
