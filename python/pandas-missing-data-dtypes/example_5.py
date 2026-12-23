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

df["signup_date"] = pd.to_datetime(
    df["signup_date"],
    errors="coerce",
    format="mixed",  # pandas 2.x helper for mixed ISO-ish inputs
)

print(df["signup_date"])
print("unparsed dates", df["signup_date"].isna().sum())
