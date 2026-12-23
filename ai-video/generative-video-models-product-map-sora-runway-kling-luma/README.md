# Which AI video tool to use in late 2026: Runway, Kling, Luma, or Pika

> Companion code for [Which AI video tool to use in late 2026: Runway, Kling, Luma, or Pika](https://analyticsmadesimple.com/tutorials/generative-video-models-product-map-sora-runway-kling-luma/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Work out the real cost of a usable clip

A cheap price per second can still be the most expensive choice if most tries are unusable. The short Python program below shows why. The prices and results are made up for practice, so replace them with current price pages and your own test.

```python
# Compare video models by the cost of one clip you can actually use.
# All prices and results below are made up for practice. Replace them with
# the current price pages and your own test runs before deciding anything.
results = {
    # model: (dollars per second, clip seconds, tries, usable clips)
    "Model A": (0.05, 5, 20, 4),
    "Model B": (0.12, 5, 20, 15),
    "Model C": (0.08, 5, 20, 9),
}

rows = []
for model, (per_second, seconds, tries, usable) in results.items():
    spent = per_second * seconds * tries
    keep_rate = usable / tries
    per_usable = spent / usable if usable else float("inf")
    rows.append((per_usable, model, keep_rate, spent))

print(f"{'model':8} {'kept':>5} {'spent':>7} {'per usable clip':>16}")
for per_usable, model, keep_rate, spent in sorted(rows):
    print(f"{model:8} {keep_rate:>5.0%} {spent:>7.2f} {per_usable:>16.2f}")
```

Running it prints:

Output shown in the post:

```text
model     kept   spent  per usable clip
Model B    75%   12.00             0.80
Model C    45%    8.00             0.89
Model A    20%    5.00             1.25
```

---

Full explanation: [Which AI video tool to use in late 2026: Runway, Kling, Luma, or Pika](https://analyticsmadesimple.com/tutorials/generative-video-models-product-map-sora-runway-kling-luma/)
