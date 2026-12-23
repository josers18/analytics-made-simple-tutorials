# Uncertainty and confidence intervals explained in plain English

> Companion code for [Uncertainty and confidence intervals explained in plain English](https://analyticsmadesimple.com/tutorials/uncertainty-and-confidence-plain-english/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Python sketch for a quick interval on a proportion

The intervals overlap a little. Overlap is not a formal test on its own. It is a warning light: the gap might be real and still sit near the edge of what this sample can pin down. A proper comparison of two proportions will give a clearer decision rule, and the earlier post on A/B test design covers that. For now, the point is this: **do not ship "+20% lift" as a board-ready fact from raw point estimates alone**.

```python
import math

def prop_interval(successes, n, z=1.96):
    p = successes / n
    se = math.sqrt(p * (1 - p) / n)
    return p, p - z * se, p + z * se

for label, k, n in [("A", 240, 2000), ("B", 200, 2000)]:
    p, lo, hi = prop_interval(k, n)
    print(f"{label}: {p:.1%} (approx {lo:.1%} to {hi:.1%})")
```

Treat this as a pocket calculator for building intuition. Production experiment tools, stats packages, or your analytics engineer's preferred method should own the official readouts. The skill you are building is knowing what question the interval answers.

---

Full explanation: [Uncertainty and confidence intervals explained in plain English](https://analyticsmadesimple.com/tutorials/uncertainty-and-confidence-plain-english/)
