# How to turn complex PDFs and tables into clean data with LlamaParse

> Companion code for [How to turn complex PDFs and tables into clean data with LlamaParse](https://analyticsmadesimple.com/tutorials/simple-pipeline-for-pdfs-and-notes-llamaindex/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Hands-on code: building the LlamaParse PDF pipeline

Make a folder called `equipment_specs` next to the script and put at least one PDF datasheet in it, plus any notes as `.md` or `.txt` files. Change `QUESTION` to ask about a value that appears in a table in your PDF. Here is the full script:

```python
import os
import sys
from pathlib import Path

from llama_cloud import LlamaCloud
from llama_index.core import Document, VectorStoreIndex
from llama_index.core.node_parser import MarkdownNodeParser

DATA_DIR = Path("./equipment_specs")
QUESTION = "What is the maximum continuous current?"

# 1. Stop early if a key or the PDFs are missing
missing = [k for k in ("LLAMA_CLOUD_API_KEY", "OPENAI_API_KEY") if not os.environ.get(k)]
if missing:
    sys.exit("Set " + " and ".join(missing) + " first.")
if not any(DATA_DIR.glob("*.pdf")):
    sys.exit(f"Put at least one PDF in {DATA_DIR.resolve()} and run again.")

client = LlamaCloud()  # reads LLAMA_CLOUD_API_KEY


def parse_pdf(path):
    """Send one PDF to LlamaParse and return all its pages as Markdown."""
    uploaded = client.files.create(file=path, purpose="parse")
    result = client.parsing.parse(
        file_id=uploaded.id,
        tier="agentic",
        version="latest",
        agentic_options={
            "custom_prompt": "This is an equipment datasheet. "
            "Keep every table as a Markdown table with its column headers."
        },
        expand=["markdown"],
    )
    pages = [getattr(page, "markdown", "") for page in result.markdown.pages]
    return "\n\n".join(pages)


# 2. Route each file: PDFs go to LlamaParse, notes are read locally
documents = []
for path in sorted(DATA_DIR.iterdir()):
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        text = parse_pdf(path)
    elif suffix in (".md", ".txt"):
        text = path.read_text(encoding="utf-8")
    else:
        continue
    documents.append(Document(text=text, metadata={"file_name": path.name}))
    print(f"Read {path.name}: {len(text):,} characters")

# 3. Split at Markdown headings so each table stays in one chunk
nodes = MarkdownNodeParser().get_nodes_from_documents(documents)
print(f"Split into {len(nodes)} chunks")

# 4. Build the index and ask the question
index = VectorStoreIndex(nodes)
response = index.as_query_engine(similarity_top_k=2).query(QUESTION)

print("\nAnswer:", response.response)
print("\nChunks the answer came from:")
for hit in response.source_nodes:
    where = f"{hit.metadata.get('file_name')} {hit.metadata.get('header_path')}"
    print(f"- {where} (score {hit.score:.2f})")
    print("  " + hit.node.get_content()[:300].replace("\n", "\n  "))
```

Here is what each part does in plain words. Step 1 checks for both keys and at least one PDF, and stops with a clear message if anything is missing, so you never pay for a half-finished run. `parse_pdf` uploads one file, waits for LlamaParse to finish, and joins the Markdown of every page. Step 2 is the router: it sends PDFs to `parse_pdf`, reads notes directly, and skips anything else. Step 3 splits the text at headings. Step 4 builds the index, asks the question, and prints the answer followed by the chunks it was based on.

---

Full explanation: [How to turn complex PDFs and tables into clean data with LlamaParse](https://analyticsmadesimple.com/tutorials/simple-pipeline-for-pdfs-and-notes-llamaindex/)
