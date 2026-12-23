# How to spend your first hour with Kimi, Moonshot AI's assistant for long documents

> Companion code for [How to spend your first hour with Kimi, Moonshot AI's assistant for long documents](https://analyticsmadesimple.com/tutorials/first-hour-with-kimi-docs-research-writing/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Minutes 50 to 60: how do you turn the table into a memo you can defend?

Before you send it, check the table. Here is a short script that reads a table like the one above and flags rows with no quote or no location. The answer it checks is made up for practice, and it needs only Python.

```python
# Made-up answer pasted from a chat, in the table shape the prompt asks for
answer = """| Topic | Old contract | New proposal | Quote | Where |
|---|---|---|---|---|
| Price increase | Capped at 3% a year | Capped at 7% a year | "annual increases shall not exceed seven percent" | New proposal, section 4.2 |
| Data deletion | 30 days after the end | Not stated | NOT IN SOURCE | |
| Liability cap | 12 months of fees | 6 months of fees | | New proposal, section 9.1 |"""

rows = [line.strip("|").split("|") for line in answer.splitlines()[2:]]
for cells in rows:
    topic, quote, where = cells[0].strip(), cells[3].strip(), cells[4].strip()
    if quote == "NOT IN SOURCE":
        print(f"{topic:16} no quote: read both files yourself")
    elif not quote or not where:
        print(f"{topic:16} CHECK: missing quote or location")
    else:
        print(f"{topic:16} ok: {where}")
```

Running it prints:

Output shown in the post:

```text
Price increase   ok: New proposal, section 4.2
Data deletion    no quote: read both files yourself
Liability cap    CHECK: missing quote or location
```

---

Full explanation: [How to spend your first hour with Kimi, Moonshot AI's assistant for long documents](https://analyticsmadesimple.com/tutorials/first-hour-with-kimi-docs-research-writing/)
