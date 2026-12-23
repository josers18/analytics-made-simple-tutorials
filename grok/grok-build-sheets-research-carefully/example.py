# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use Grok Build on spreadsheets without getting wrong numbers (https://analyticsmadesimple.com/tutorials/grok-build-sheets-research-carefully/)
# License: MIT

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
