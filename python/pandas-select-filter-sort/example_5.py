# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Selecting, filtering, and sorting in pandas (https://analyticsmadesimple.com/tutorials/pandas-select-filter-sort/)
# License: MIT

import pandas as pd

orders = pd.read_csv("hello_orders.csv")

# One column as a Series
regions = orders["region"]

# Several columns as a DataFrame (note the double brackets)
slim = orders[["order_id", "region", "revenue"]]

print(slim.head())

# Same filter + column project with loc
east_ids = orders.loc[orders["region"] == "East", ["order_id", "revenue"]]

# First three rows, first two columns by position
corner = orders.iloc[:3, :2]

print(east_ids)
print(corner)
