# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Pandas DataFrames explained: rows, columns, and column types (https://analyticsmadesimple.com/tutorials/dataframes-as-tables/)
# License: MIT

import pandas as pd

orders = pd.read_csv("hello_orders.csv")

print(orders.head())
print("shape:", orders.shape)
print("columns:", orders.columns.tolist())

print(orders.dtypes)
print(orders.info())
