# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to add notes and callouts that make a chart's point obvious (https://analyticsmadesimple.com/tutorials/the-annotation-habit/)
# License: MIT

import matplotlib.pyplot as plt

regions = ["East", "Central", "West", "International"]
coverage = [3.4, 2.8, 1.4, 2.2]
target = 3.0
colors = ["#9ca3af", "#9ca3af", "#c2410c", "#9ca3af"]  # highlight West

fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(regions, coverage, color=colors)
ax.axvline(target, color="#111827", linestyle="--", linewidth=1)
ax.text(target, 3.35, "Target 3.0×", ha="center", fontsize=9)
ax.set_xlabel("Pipeline coverage (×)")
ax.set_title("West coverage is 1.4× vs 3.0× target; company sits at 2.1×")
ax.annotate(
    "Largest gap (−1.6×)",
    xy=(1.4, 2),
    xytext=(2.0, 2.35),
    arrowprops=dict(arrowstyle="->", color="#111827"),
    fontsize=9,
)
ax.text(
    0,
    -0.35,
    "So what: fund a 3-week West discovery blitz; re-check next Monday.",
    transform=ax.transAxes,
    fontsize=9,
)
# footnote / source left for slide footer or fig.text
plt.tight_layout()
