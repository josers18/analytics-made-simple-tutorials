# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Which AI video tool to use in late 2026: Runway, Kling, Luma, or Pika (https://analyticsmadesimple.com/tutorials/generative-video-models-product-map-sora-runway-kling-luma/)
# License: MIT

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
