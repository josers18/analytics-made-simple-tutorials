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

east_big = orders[
    (orders["region"] == "East") & (orders["revenue"] > 5000)
]

west_or_south = orders[orders["region"].isin(["West", "South"])]

print(east_big)
print(west_or_south)
