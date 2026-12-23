# How to turn one-off pandas data cleaning into a repeatable pipeline

> Companion code for [How to turn one-off pandas data cleaning into a repeatable pipeline](https://analyticsmadesimple.com/tutorials/pandas-light-cleaning-pipeline/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Inline demo without a file

If you want to practice without reading and writing an actual CSV (a plain-text table with commas between values) file, build a raw frame directly and pass it through the same clean and validate functions, adjusting the load step as needed. Here is a tiny raw sample that mimics typical export mess:

```python
raw = pd.DataFrame(
    {
        "Order ID": [101, 102, 103, "Total"],
        "Customer ID": [" 1 ", "2", "2", ""],
        "Order Date": ["2024-06-01", "2024-06-15", "not a date", ""],
        "Amount": ["40", "12.5", "-999", "52.5"],
        "Region": ["East", "", "West", ""],
    }
)

clean = clean_orders(raw)
# Expect: total row gone, amounts numeric, -999 becomes NA, blank region NA
print(clean)
```

When you later enable `validate_orders`, the bad date row should drop via `dropna(subset=...)`, and you should see the drop count printed. That print isn't noise; it's the audit trail.

---

Full explanation: [How to turn one-off pandas data cleaning into a repeatable pipeline](https://analyticsmadesimple.com/tutorials/pandas-light-cleaning-pipeline/)
