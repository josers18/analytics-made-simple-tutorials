# How much can Kimi really read at once? Long documents explained

> Companion code for [How much can Kimi really read at once? Long documents explained](https://analyticsmadesimple.com/tutorials/kimi-long-context-windows-without-mythology/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## How do you get answers you can check?

Checking the quotes takes seconds, and a short script can do it for you. The one below uses a made-up filing and three quotes a model might return, and reports whether each quote really appears in the source. It needs only Python.

```python
import re

# Made-up filing text and quotes for practice
filing = """Item 3. Legal Proceedings. In March the state Department of
Environmental Quality opened an investigation into groundwater at the
Riverside facility. The Company has not recorded a reserve because the
amount of any loss cannot yet be estimated."""

quotes = [
    "opened an investigation into groundwater at the Riverside facility",
    "The Company has recorded a reserve of $2 million",
    "the amount of any loss cannot yet be estimated",
]


def norm(text):
    """Lowercase and squeeze line breaks and spaces, so wrapping does not matter."""
    return re.sub(r"\s+", " ", text).strip().lower()


source = norm(filing)
for q in quotes:
    status = "found" if norm(q) in source else "NOT IN SOURCE"
    print(f"{status:14} {q}")
```

Running it prints:

Output shown in the post:

```text
found          opened an investigation into groundwater at the Riverside facility
NOT IN SOURCE  The Company has recorded a reserve of $2 million
found          the amount of any loss cannot yet be estimated
```

---

Full explanation: [How much can Kimi really read at once? Long documents explained](https://analyticsmadesimple.com/tutorials/kimi-long-context-windows-without-mythology/)
