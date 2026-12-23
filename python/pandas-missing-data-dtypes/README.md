# How to clean up missing values and wrong column types in pandas

> Companion code for [How to clean up missing values and wrong column types in pandas](https://analyticsmadesimple.com/tutorials/pandas-missing-data-dtypes/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)
- [`example_3.py`](./example_3.py)
- [`example_4.py`](./example_4.py)
- [`example_5.py`](./example_5.py)
- [`example_6.py`](./example_6.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Profile before you “fix”

Never start with `dropna()` as a reflex, because you cannot judge the damage until you count it. Start by counting.

```python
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
```

**Example output:**

## Empty string versus NaN

Filters behave differently for each kind of missing value. The filter `df[df["email"].isna()]` will not catch `""`, and grouping by region treats `"Unknown"` as a real category while treating `NaN` as missing, which is often left out of the groups depending on settings. The fix is to standardize early:

```python
# Strip whitespace, then turn pure blanks into true missing
df["email"] = df["email"].replace(r"^\s*$", pd.NA, regex=True)

# Map explicit placeholders used by your systems
df["region"] = df["region"].replace(
    {
        "Unknown": pd.NA,
        "N/A": pd.NA,
        "n/a": pd.NA,
        "null": pd.NA,
    }
)

print(df[["email", "region"]])
print(df[["email", "region"]].isna().sum())
```

Write down the placeholder list for your company. Marketing might use `"TBD"`, and finance might use `"#N/A"` from spreadsheet exports. One shared cleaning function beats five notebooks with five different opinions.

## Three ways to handle a null: leave it, fill it, or drop it

There are three legitimate policies, and each fits a different situation.

```python
# Example policies (illustrative, not universal laws)
df["discount_rate"] = df.get("discount_rate", 0)  # if column exists elsewhere
# Prefer explicit fill after you create/clean the column:
# df["discount_rate"] = df["discount_rate"].fillna(0)

# Drop rows only when the analysis requires the field
need_email = df.dropna(subset=["email"])
print("kept", len(need_email), "of", len(df))

# Drop a column that is 95% empty and unused in the question
# df = df.drop(columns=["legacy_field"])
```

Always record how many rows you drop. “I cleaned the file” is not a method, but “dropped 12 of 10,400 rows missing signup_date (0.12%)” is one. If you drop 30% of rows because dates failed to parse, you do not have a cleaning step, you have a data quality incident.

## Cast numbers safely

`astype(float)` is a blunt tool, because one bad value makes the whole cast fail. A better choice is `pd.to_numeric` with `errors="coerce"`, which turns any value it cannot read into NaN so you can count them.

```python
df["amount_raw"] = df["amount"]

df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Legacy sentinel: -999 means missing, not a refund of nine hundred ninety-nine
df.loc[df["amount"] == -999, "amount"] = pd.NA

bad_amount = df["amount"].isna().sum()
print("amount nulls after cast", bad_amount)
print(df[["amount_raw", "amount"]])
```

**Example:**

## Cast dates safely

Dates are the other classic trap. Mixed formats, blank strings, and words like `"pending"` often show up in the same column. Use `pd.to_datetime` with coercion, then measure the damage.

```python
df["signup_date"] = pd.to_datetime(
    df["signup_date"],
    errors="coerce",
    format="mixed",  # pandas 2.x helper for mixed ISO-ish inputs
)

print(df["signup_date"])
print("unparsed dates", df["signup_date"].isna().sum())
```

**Example:**

## Worked mini cleanup

Now put the pieces together on the small example table so you can see one full pass from top to bottom.

```python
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
```

Notice that the function returns a new table and prints a small report. That habit prepares you for the next post, which chains cleaning steps into a pipeline (a set of steps you run in order to clean or move data), and it means every step leaves a visible check instead of a mystery cell.

---

Full explanation: [How to clean up missing values and wrong column types in pandas](https://analyticsmadesimple.com/tutorials/pandas-missing-data-dtypes/)
