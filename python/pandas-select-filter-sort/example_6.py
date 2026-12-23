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

# Clear chain: parentheses let you break lines
result = (
    orders.loc[orders["revenue"] > 3000, ["order_id", "region", "revenue"]]
    .sort_values("revenue", ascending=False)
    .reset_index(drop=True)
)

print(result)
