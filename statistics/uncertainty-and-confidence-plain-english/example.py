# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Uncertainty and confidence intervals explained in plain English (https://analyticsmadesimple.com/tutorials/uncertainty-and-confidence-plain-english/)
# License: MIT

import math

def prop_interval(successes, n, z=1.96):
    p = successes / n
    se = math.sqrt(p * (1 - p) / n)
    return p, p - z * se, p + z * se

for label, k, n in [("A", 240, 2000), ("B", 200, 2000)]:
    p, lo, hi = prop_interval(k, n)
    print(f"{label}: {p:.1%} (approx {lo:.1%} to {hi:.1%})")
