# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to set up Python for data analysis without getting stuck (https://analyticsmadesimple.com/tutorials/python-setup-without-tears/)
# License: MIT

import pandas as pd

orders = pd.read_csv("hello_orders.csv")

print(orders.head())
print(orders.shape)
print(orders.columns.tolist())
