# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Common chart mistakes that mislead people, and how to fix them (https://analyticsmadesimple.com/tutorials/common-chart-crimes-and-fixes/)
# License: MIT

import numpy as np
import matplotlib.pyplot as plt

tiers = ["Free", "Pro", "Business"]
before = [18, 41, 55]
after = [27, 42, 54]
x = np.arange(len(tiers))
width = 0.35

fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(x - width/2, before, width, label="Before", color="#9ca3af")
ax.bar(x + width/2, after, width, label="After", color="#c2410c")
ax.set_xticks(x, tiers)
ax.set_ylabel("Weekly activation rate (%)")
ax.set_ylim(0, 70)
ax.set_title("Free-tier activation rose 18% → 27% after onboarding; paid flat")
ax.legend()
ax.annotate(
    "+9 pp",
    xy=(0 + width/2, 27),
    xytext=(0.35, 34),
    arrowprops=dict(arrowstyle="->"),
    fontsize=9,
)
ax.text(
    0,
    -0.18,
    "So what: keep onboarding live; next test empty-state for free tier.",
    transform=ax.transAxes,
    fontsize=9,
)
plt.tight_layout()
