# How to design accessible charts that everyone can read

> Companion code for [How to design accessible charts that everyone can read](https://analyticsmadesimple.com/tutorials/accessible-charts-for-real-users/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Worked example: redesign a traffic-light KPI chart

You can also sketch the same idea in code when you control the rendering. The charting library (the add-on code that draws the chart) does not matter, because the point is a second visual cue and explicit numbers.

```python
# Conceptual: plot three cohorts with linestyle + marker, not color alone
import matplotlib.pyplot as plt

weeks = list(range(1, 9))
free =  [12, 14, 15, 16, 17, 18, 18, 19]
paid =  [28, 29, 30, 31, 32, 33, 34, 34]
ent =   [22, 21, 20, 21, 22, 24, 25, 26]

fig, ax = plt.subplots()
ax.plot(weeks, free, linestyle="-",  marker="o", label="Free trial")
ax.plot(weeks, paid, linestyle="--", marker="s", label="Paid self-serve")
ax.plot(weeks, ent,  linestyle=":",  marker="^", label="Enterprise")
ax.set_xlabel("Week")
ax.set_ylabel("Adoption rate (%)")
ax.set_title("Enterprise adoption still below paid self-serve")
ax.legend()
for y, name in [(free[-1], "Free"), (paid[-1], "Paid"), (ent[-1], "Ent")]:
    ax.annotate(f"{y}%", (weeks[-1], y))
plt.show()
```

This pattern buys you three things. A grayscale printout still shows three distinct series, a color-blind viewer can use the marker shapes, and an export that works with screen readers can quote the title and the annotated values. None of that required a special accessibility product. It only required refusing to tell the story with color alone.

---

Full explanation: [How to design accessible charts that everyone can read](https://analyticsmadesimple.com/tutorials/accessible-charts-for-real-users/)
