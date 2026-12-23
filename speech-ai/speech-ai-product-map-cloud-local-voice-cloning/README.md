# Which speech AI tool to use: cloud services, local models, or voice cloning

> Companion code for [Which speech AI tool to use: cloud services, local models, or voice cloning](https://analyticsmadesimple.com/tutorials/speech-ai-product-map-cloud-local-voice-cloning/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A router you can run

The short Python program below asks those questions of four made-up jobs, picks a kind of tool for each, and estimates the month’s cloud bill. The prices are placeholders, so copy current ones from each vendor’s pricing page. It needs nothing beyond Python.

```python
# Route each speech request to a kind of tool, then estimate a month's cloud bill.
# Prices are made-up placeholders; copy current ones from each vendor's pricing page.
CLOUD_PRICE_PER_1000_CHARS = {"expressive cloud voice": 0.20, "fast cloud voice": 0.05}

requests = [
    {"job": "read patient notes aloud", "private": True, "live": False, "expressive": False, "chars": 4_000_000},
    {"job": "phone support replies", "private": False, "live": True, "expressive": False, "chars": 6_000_000},
    {"job": "product video narration", "private": False, "live": False, "expressive": True, "chars": 50_000},
    {"job": "internal status alerts", "private": False, "live": False, "expressive": False, "chars": 9_000_000},
]


def route(r):
    if r["private"]:
        return "model on your own hardware"
    if r["live"]:
        return "fast cloud voice"
    if r["expressive"]:
        return "expressive cloud voice"
    return "model on your own hardware"


total = 0.0
for r in requests:
    tool = route(r)
    cost = CLOUD_PRICE_PER_1000_CHARS.get(tool, 0.0) * r["chars"] / 1000
    total += cost
    print(f"{r['job']:26} -> {tool:28} ${cost:,.2f}")
print(f"{'cloud bill this month':26}    {'':28} ${total:,.2f}")
```

Running it prints:

Output shown in the post:

```text
read patient notes aloud   -> model on your own hardware   $0.00
phone support replies      -> fast cloud voice             $300.00
product video narration    -> expressive cloud voice       $10.00
internal status alerts     -> model on your own hardware   $0.00
cloud bill this month                                      $310.00
```

---

Full explanation: [Which speech AI tool to use: cloud services, local models, or voice cloning](https://analyticsmadesimple.com/tutorials/speech-ai-product-map-cloud-local-voice-cloning/)
