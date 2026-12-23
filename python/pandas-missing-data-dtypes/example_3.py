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

# Example policies (illustrative, not universal laws)
df["discount_rate"] = df.get("discount_rate", 0)  # if column exists elsewhere
# Prefer explicit fill after you create/clean the column:
# df["discount_rate"] = df["discount_rate"].fillna(0)

# Drop rows only when the analysis requires the field
need_email = df.dropna(subset=["email"])
print("kept", len(need_email), "of", len(df))

# Drop a column that is 95% empty and unused in the question
# df = df.drop(columns=["legacy_field"])
