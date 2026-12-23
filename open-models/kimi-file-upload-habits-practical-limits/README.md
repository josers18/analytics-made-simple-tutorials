# What to know before you upload files to Kimi, Moonshot AI's assistant

> Companion code for [What to know before you upload files to Kimi, Moonshot AI's assistant](https://analyticsmadesimple.com/tutorials/kimi-file-upload-habits-practical-limits/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Why are spreadsheets the riskiest files to upload?

The fix is to upload a flat file: a CSV (plain text with one row per line and commas between values) or a simple text table, with every merged value written into each row it covers. The short script below does that for a made-up price sheet. It needs only Python.

```python
# A made-up price sheet as it looks after a spreadsheet is flattened to rows.
# The supplier cell was merged across three rows, so only the first row has it,
# and someone cleared two rows with backspace instead of deleting them.
raw = [
    ["supplier", "part_number", "unit_price_usd"],
    ["Supplier A", "C-104-X", "10.05"],
    ["", "C-220-B", "4.80"],
    ["", "", ""],
    ["Supplier B", "R-310-K", "0.42"],
    ["", "", ""],
]

header, rows = raw[0], raw[1:]
clean, last_supplier = [], ""
for row in rows:
    if not any(cell.strip() for cell in row):
        continue  # a ghost row: nothing in it
    supplier = row[0] or last_supplier  # repeat the merged value
    last_supplier = supplier
    clean.append([supplier] + row[1:])

print("| " + " | ".join(header) + " |")
print("|" + "---|" * len(header))
for row in clean:
    print("| " + " | ".join(row) + " |")
print(f"\nkept {len(clean)} of {len(rows)} rows")
```

Running it prints:

Output shown in the post:

```text
| supplier | part_number | unit_price_usd |
|---|---|---|
| Supplier A | C-104-X | 10.05 |
| Supplier A | C-220-B | 4.80 |
| Supplier B | R-310-K | 0.42 |

kept 3 of 5 rows
```

---

Full explanation: [What to know before you upload files to Kimi, Moonshot AI's assistant](https://analyticsmadesimple.com/tutorials/kimi-file-upload-habits-practical-limits/)
