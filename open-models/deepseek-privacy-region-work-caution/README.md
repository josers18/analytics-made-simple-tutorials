# Is DeepSeek safe for work? Privacy and where your data goes

> Companion code for [Is DeepSeek safe for work? Privacy and where your data goes](https://analyticsmadesimple.com/tutorials/deepseek-privacy-region-work-caution/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs your own `benefits_export_v3.csv` input file.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## What to send your team before standup

You then dropped a tiny checker so the next rushed morning would fail closed on its own. The script does not "secure DeepSeek." It refuses to bless a paste when the CSV header still contains the columns that caused the problem.

```python
from pathlib import Path
import csv

BAN_COLUMNS = {
    "member_id",
    "ssn_last4",
    "dob",
    "last_name",
    "first_name",
    "email",
    "phone",
    "plan_code",
    "employer_group",
}

def columns_in(path):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return set(reader.fieldnames or [])

def paste_ok(path):
    hits = columns_in(path) & BAN_COLUMNS
    if hits:
        print("Do not paste. Banned columns present:")
        for name in sorted(hits):
            print(" ", name)
        return False
    print("No banned columns in the header. Still ask whether the rows are public.")
    return False if "benefits" in Path(path).name.lower() else True

if __name__ == "__main__":
    paste_ok("benefits_export_v3.csv")
```

Run that against an employee file and it prints every sensitive column in the header, then returns `False`. The filename check is petty on purpose: a file named `benefits_*.csv` should not get a cheerful green light just because someone deleted the header names and left the same 28 keys sitting in column A. If you want a toy file to test the script, keep `M-TOY-01` style IDs and skip the real export entirely.

---

Full explanation: [Is DeepSeek safe for work? Privacy and where your data goes](https://analyticsmadesimple.com/tutorials/deepseek-privacy-region-work-caution/)
