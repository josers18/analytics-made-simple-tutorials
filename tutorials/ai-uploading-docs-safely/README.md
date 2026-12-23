# How to upload documents to AI tools safely

> Companion code for [How to upload documents to AI tools safely](https://analyticsmadesimple.com/tutorials/ai-uploading-docs-safely/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs your own `p18-clause9.txt` input file.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A tiny email pass you can run

A pattern search will not rescue a whole exhibit by itself, but it will catch the easy email addresses in a plain text file. Save the clause as plain text first. This toy script (a small program file) uses four fake addresses on purpose, and you should run it on a copy, never on the only original.

```python
import re
from pathlib import Path

EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

raw = Path("p18-clause9.txt").read_text()
found = EMAIL.findall(raw)
cleaned = EMAIL.sub("[EMAIL]", raw)
Path("p18-clause9-redacted.txt").write_text(cleaned)

print(f"emails_found\t{len(found)}")
print("token\tafter")
for token in found:
    print(f"{token}\t[EMAIL]")
```

This table shows what that code prints on the toy extract:

---

Full explanation: [How to upload documents to AI tools safely](https://analyticsmadesimple.com/tutorials/ai-uploading-docs-safely/)
