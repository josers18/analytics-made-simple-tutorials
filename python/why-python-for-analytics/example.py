# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Why Python for analytics (and when to stay in SQL or Sheets) (https://analyticsmadesimple.com/tutorials/why-python-for-analytics/)
# License: MIT

import pandas as pd

orders = pd.read_csv("orders.csv")

by_region = (
    orders.groupby("region", as_index=False)["revenue"]
    .sum()
    .rename(columns={"revenue": "total_revenue"})
)

result = by_region[by_region["total_revenue"] > 10000].sort_values(
    "total_revenue", ascending=False
)

print(result)
