# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Intro to plotting for analysis (https://analyticsmadesimple.com/tutorials/pandas-plotting-for-analysis/)
# License: MIT

import pandas as pd
import matplotlib.pyplot as plt

# Pretend this is the output of a clean pipeline (the earlier cleaning posts)
weekly = pd.DataFrame({
    "region": ["East", "West", "North", "South"],
    "orders": [120, 95, 40, 22],
    "sales": [18400, 15100, 6200, 3100],
})

weekly = weekly.sort_values("sales", ascending=True)  # horizontal bars read well

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(weekly["region"], weekly["sales"], color="#0f766e")
ax.set_title("Sales by region: East and West dominate this week")
ax.set_xlabel("Sales (USD)")
ax.set_ylabel("")
for i, row in weekly.reset_index(drop=True).iterrows():
    ax.text(row["sales"] + 200, i, f"{int(row['orders'])} orders", va="center", fontsize=9)
fig.tight_layout()
fig.savefig("region_support_context.png", dpi=160)
plt.show()

print("Share-ready sentence:")
print(
    "East and West produced most sales this week; "
    "South volume is small even if percent growth looks loud."
)
