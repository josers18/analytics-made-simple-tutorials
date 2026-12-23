# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to standardize messy category names in your data (https://analyticsmadesimple.com/tutorials/standardizing-categories-and-names/)
# License: MIT

import re
import pandas as pd

def norm_label(s: str) -> str:
    if s is None or (isinstance(s, float) and pd.isna(s)):
        return ""
    s = str(s).strip().lower()
    s = re.sub(r"\s+", " ", s)
    s = s.replace("u.s.", "us").replace("u.s", "us")
    return s

df = pd.DataFrame({"region_raw": ["US", " usa", "U.S.", "EMEA", "Europe", ""]})
df["region_norm"] = df["region_raw"].map(norm_label)
print(df)
