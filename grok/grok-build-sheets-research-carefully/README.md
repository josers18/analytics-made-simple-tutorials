# How to use Grok Build on spreadsheets without getting wrong numbers

> Companion code for [How to use Grok Build on spreadsheets without getting wrong numbers](https://analyticsmadesimple.com/tutorials/grok-build-sheets-research-carefully/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A worked mini model with toy margins

Here are three kits with the same 8.4% tax mistake in the first formula and the same fix in the second. Run this even if the xlsx already looks right.

```python
rows = [
    {"sku": "KIT-214", "list_price_tax_in": 48.00, "tax_rate": 0.084, "unit_cost": 22.50},
    {"sku": "KIT-088", "list_price_tax_in": 36.00, "tax_rate": 0.084, "unit_cost": 19.00},
    {"sku": "KIT-301", "list_price_tax_in": 60.00, "tax_rate": 0.084, "unit_cost": 28.75},
]

print("sku, wrong_margin_pct, right_margin_pct, pre_tax")
for r in rows:
    wrong = (r["list_price_tax_in"] - r["unit_cost"]) / r["list_price_tax_in"]
    pre_tax = r["list_price_tax_in"] / (1 + r["tax_rate"])
    right = (pre_tax - r["unit_cost"]) / pre_tax
    print(
        f"{r['sku']}, {wrong * 100:.1f}, {right * 100:.1f}, {pre_tax:.2f}"
    )
```

Here is what that code prints. These are toy numbers, not a market study.

---

Full explanation: [How to use Grok Build on spreadsheets without getting wrong numbers](https://analyticsmadesimple.com/tutorials/grok-build-sheets-research-carefully/)
