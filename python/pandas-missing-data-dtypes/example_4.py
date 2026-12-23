# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to clean up missing values and wrong column types in pandas (https://analyticsmadesimple.com/tutorials/pandas-missing-data-dtypes/)
# License: MIT

import pandas as pd
import numpy as np

df = pd.DataFrame(
    {
        "customer_id": [1, 2, 3, 4, 5],
        "email": ["a@x.com", "", "c@x.com", None, "e@x.com"],
        "region": ["East", "West", "Unknown", "East", None],
        "amount": ["40.5", "12", "n/a", "30", "-999"],
        "signup_date": ["2024-01-03", "2024/02/10", "", "not a date", "2024-05-01"],
    }
)

print(df.isna().sum())
print((df == "").sum())
print(df.dtypes)

df["amount_raw"] = df["amount"]

df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Legacy sentinel: -999 means missing, not a refund of nine hundred ninety-nine
df.loc[df["amount"] == -999, "amount"] = pd.NA

bad_amount = df["amount"].isna().sum()
print("amount nulls after cast", bad_amount)
print(df[["amount_raw", "amount"]])
