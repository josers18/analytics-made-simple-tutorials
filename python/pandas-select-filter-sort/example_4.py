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

by_revenue = orders.sort_values("revenue", ascending=False)

by_region_then_revenue = orders.sort_values(
    ["region", "revenue"], ascending=[True, False]
)

print(by_revenue)
print(by_region_then_revenue)
