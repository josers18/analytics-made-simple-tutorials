# How to use the Grok Build coding agent safely on your project

> Companion code for [How to use the Grok Build coding agent safely on your project](https://analyticsmadesimple.com/tutorials/grok-build-explore-change-check/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)
- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Check: run, test, open the diff

Then leave the TUI (or open a second terminal) and run git yourself:

```bash
git status
git diff --stat
git diff exports/csv_writer.py
```

These three git commands show which files changed, how many lines changed in each, and the exact lines changed in the CSV writer. Run them yourself, outside the AI tool, so you check the real changes instead of the tool's summary of them.

## A worked toy example: format ship_date

Before:

```python
from datetime import datetime

def format_ship_date(value):
    """value arrives as YYYY-MM-DD from the warehouse DB."""
    parsed = datetime.strptime(value, "%Y-%m-%d")
    return parsed.strftime("%m/%d/%y")

samples = ["2026-08-18", "2026-08-19", "2026-01-05"]
for raw in samples:
    print(raw, "->", format_ship_date(raw))
```

This is what that prints on the morning of the 327 rejected rows:

After. It is the same function with one format string, no new package, and no extra files.

```python
from datetime import datetime

def format_ship_date(value):
    """Scanner contract: YYYY-MM-DD only."""
    parsed = datetime.strptime(value, "%Y-%m-%d")
    return parsed.strftime("%Y-%m-%d")

samples = ["2026-08-18", "2026-08-19", "2026-01-05"]
for raw in samples:
    print(raw, "->", format_ship_date(raw))
```

This is what the code prints after the one-line change:

---

Full explanation: [How to use the Grok Build coding agent safely on your project](https://analyticsmadesimple.com/tutorials/grok-build-explore-change-check/)
