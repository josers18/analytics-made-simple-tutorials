# First useful tasks to try with a Llama model

> Companion code for [First useful tasks to try with a Llama model](https://analyticsmadesimple.com/tutorials/first-useful-llama-tasks/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs your own `clauses_toy.tsv` input file.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Light code: a 12-line transform, then you run it

Ask for this exact shape: standard library only, one file, print the matches, and print zero clearly when there are none. Paste your file's header so the model sees the `page` and `clause` columns. Tell it the search term is a string you will swap in yourself, not a dollar amount it should try to guess.

```python
# Grain: one printed line per matching clause. Toy TSV only.
from pathlib import Path
needle = "1.2 million"
path = Path("clauses_toy.tsv")
rows = path.read_text().splitlines()[1:]
hits = 0
for row in rows:
    page, text = row.split("\t", 1)
    if needle.lower() in text.lower():
        hits += 1
        print(f"p.{page}: {text.strip()}")
print(f"matches={hits}. Zero means the quote is not in the excerpt.")
```

Here is what that script prints against the test excerpt:

Output shown in the post:

```text
matches=0. Zero means the quote is not in the excerpt.
```

---

Full explanation: [First useful tasks to try with a Llama model](https://analyticsmadesimple.com/tutorials/first-useful-llama-tasks/)
