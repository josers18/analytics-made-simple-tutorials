# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to turn one-off pandas data cleaning into a repeatable pipeline (https://analyticsmadesimple.com/tutorials/pandas-light-cleaning-pipeline/)
# License: MIT

import pandas as pd
from pathlib import Path

# --- config (edit only this block for a new week) ---
INPUT_PATH = Path("data/orders_raw.csv")
AS_OF = "2024-06-30"
MIN_AMOUNT = 0

def load_orders(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"loaded rows={len(df)} cols={list(df.columns)}")
    return df

def clean_orders(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()

    # Standard names
    out = out.rename(
        columns={
            "Order ID": "order_id",
            "Customer ID": "customer_id",
            "Order Date": "order_date",
            "Amount": "amount",
            "Region": "region",
        }
    )

    # Drop spreadsheet total rows if present
    out = out[out["order_id"].astype(str).str.lower() != "total"]

    # Text nulls
    out["region"] = out["region"].replace(r"^\s*$", pd.NA, regex=True)
    out["region"] = out["region"].replace({"Unknown": pd.NA, "N/A": pd.NA})

    # Types
    out["amount"] = pd.to_numeric(out["amount"], errors="coerce")
    out.loc[out["amount"] == -999, "amount"] = pd.NA
    out["order_date"] = pd.to_datetime(out["order_date"], errors="coerce")
    out["customer_id"] = out["customer_id"].astype("string").str.strip()

    print(
        "after clean",
        f"rows={len(out)}",
        f"amount_nulls={out['amount'].isna().sum()}",
        f"date_nulls={out['order_date'].isna().sum()}",
    )
    return out

def validate_orders(df: pd.DataFrame, as_of: str, min_amount: float) -> pd.DataFrame:
    out = df.copy()
    as_of_ts = pd.Timestamp(as_of)

    # Required fields for this analysis
    before = len(out)
    out = out.dropna(subset=["order_id", "customer_id", "order_date", "amount"])
    dropped = before - len(out)
    print(f"dropped incomplete rows={dropped}")

    if out["order_id"].duplicated().any():
        raise ValueError("order_id is not unique after clean")

    if (out["amount"] < min_amount).any():
        bad = (out["amount"] < min_amount).sum()
        raise ValueError(f"found {bad} rows below min_amount={min_amount}")

    if out["order_date"].max() > as_of_ts:
        raise ValueError("order_date contains values after AS_OF")

    print(f"validated rows={len(out)}")
    return out

def summarize_orders(df: pd.DataFrame) -> pd.DataFrame:
    summary = (
        df.groupby("region", dropna=False, as_index=False)
        .agg(
            orders=("order_id", "count"),
            revenue=("amount", "sum"),
            customers=("customer_id", "nunique"),
        )
        .sort_values("revenue", ascending=False)
    )
    print(summary)
    return summary

def run_pipeline(path: Path = INPUT_PATH) -> tuple[pd.DataFrame, pd.DataFrame]:
    raw = load_orders(path)
    clean = clean_orders(raw)
    good = validate_orders(clean, AS_OF, MIN_AMOUNT)
    summary = summarize_orders(good)
    return good, summary

# On a fresh kernel, one call:
# clean_df, region_summary = run_pipeline()


# --- try it on five made-up rows ---
raw = pd.DataFrame(
    {
        "Order ID": [101, 102, 103, "Total"],
        "Customer ID": [" 1 ", "2", "2", ""],
        "Order Date": ["2024-06-01", "2024-06-15", "not a date", ""],
        "Amount": ["40", "12.5", "-999", "52.5"],
        "Region": ["East", "", "West", ""],
    }
)

clean = clean_orders(raw)
# Expect: total row gone, amounts numeric, -999 becomes NA, blank region NA
print(clean)
