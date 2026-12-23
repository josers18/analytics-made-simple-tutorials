# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: First useful tasks to try with a Llama model (https://analyticsmadesimple.com/tutorials/first-useful-llama-tasks/)
# License: MIT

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
