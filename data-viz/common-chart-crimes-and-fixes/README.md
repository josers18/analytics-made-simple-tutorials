# Common chart mistakes that mislead people, and how to fix them

> Companion code for [Common chart mistakes that mislead people, and how to fix them](https://analyticsmadesimple.com/tutorials/common-chart-crimes-and-fixes/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Repair plan

A code sketch of the main bars follows, in case you build charts in Python. The same idea works in any tool.

```python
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
```

This is what that code draws, as example output from the snippet above.

---

Full explanation: [Common chart mistakes that mislead people, and how to fix them](https://analyticsmadesimple.com/tutorials/common-chart-crimes-and-fixes/)
