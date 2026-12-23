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

def clean_customers(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()

    # 1) Normalize text nulls
    for col in ["email", "region"]:
        out[col] = out[col].replace(r"^\s*$", pd.NA, regex=True)
    out["region"] = out["region"].replace({"Unknown": pd.NA, "N/A": pd.NA})

    # 2) Numbers
    out["amount"] = pd.to_numeric(out["amount"], errors="coerce")
    out.loc[out["amount"] == -999, "amount"] = pd.NA

    # 3) Dates
    out["signup_date"] = pd.to_datetime(out["signup_date"], errors="coerce", format="mixed")

    # 4) Report
    report = {
        "rows": len(out),
        "email_nulls": int(out["email"].isna().sum()),
        "region_nulls": int(out["region"].isna().sum()),
        "amount_nulls": int(out["amount"].isna().sum()),
        "signup_nulls": int(out["signup_date"].isna().sum()),
        "dtypes": out.dtypes.astype(str).to_dict(),
    }
    print(report)
    return out

clean = clean_customers(df)
print(clean)
