# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What does bad data mean? How to name the problem so you can fix it (https://analyticsmadesimple.com/tutorials/what-bad-data-actually-means/)
# License: MIT

import pandas as pd

df = pd.read_csv("tickets_raw.csv")
print("rows", len(df))
print("distinct ticket_id", df["ticket_id"].nunique())
print("null email", df["customer_email"].isna().sum())
print(df["status"].value_counts(dropna=False))
print(df["region"].value_counts(dropna=False))
print("dup ticket rows", df.duplicated(subset=["ticket_id"]).sum())
