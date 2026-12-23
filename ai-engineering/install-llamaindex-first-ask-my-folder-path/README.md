# How to install LlamaIndex and build a script that answers questions about your files

> Companion code for [How to install LlamaIndex and build a script that answers questions about your files](https://analyticsmadesimple.com/tutorials/install-llamaindex-first-ask-my-folder-path/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)
- [`example.py`](./example.py)

## How to run

- `example.py` needs the `llama_index` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Install only the packages you need

Create a separate Python environment so these packages do not clash with other projects, then install the pieces this script uses. The commands below are typed in a terminal, the text window where you run commands:

```bash
# 1. Create and activate an isolated Python virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install the lightweight core framework
pip install llama-index-core

# 3. Install the local file readers (supports TXT, PDF, DOCX, CSV)
pip install llama-index-readers-file

# 4. Install the LLM and embedding integration packages
pip install llama-index-llms-openai llama-index-embeddings-openai
```

The last line installs the connectors for OpenAI's models. If you later switch to a model that runs on your own computer through Ollama, you install `llama-index-llms-ollama` instead and change a couple of lines. The [LlamaIndex starter guide](https://developers.llamaindex.ai/python/framework/getting_started/starter_example/) lists the current install steps.

## The complete Ask My Folder script

The script below checks for a saved index first and only builds a new one if none exists. Before running it, set an OpenAI API key, the password-like key that lets a program use OpenAI's models, and put your files in a folder called `reports`. Building the index costs a small amount in OpenAI fees, and later runs only pay for answering questions. The model name in the script is an example: check OpenAI's model list and use a current small model.

```python
import os
import sys
from pathlib import Path
from llama_index.core import (
    SimpleDirectoryReader,
    VectorStoreIndex,
    StorageContext,
    load_index_from_storage,
    Settings
)
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding

# 1. Ensure API key is configured
if not os.environ.get("OPENAI_API_KEY"):
    print("Error: Please export OPENAI_API_KEY before running this script.")
    sys.exit(1)

# 2. Configure default models globally via Settings
# Model names change: check OpenAI's model list and use a current small model.
Settings.llm = OpenAI(model="gpt-6-luna", temperature=0.1)
Settings.embed_model = OpenAIEmbedding(model="text-embedding-3-small")

DATA_DIR = Path("./reports")
STORAGE_DIR = Path("./storage")

# 3. Check for existing persisted index on disk
if STORAGE_DIR.exists() and any(STORAGE_DIR.iterdir()):
    print("Found existing index in ./storage. Loading cached vectors...")
    storage_context = StorageContext.from_defaults(persist_dir=str(STORAGE_DIR))
    index = load_index_from_storage(storage_context)
else:
    print(f"Scanning directory {DATA_DIR} for new documents...")
    if not DATA_DIR.exists():
        print(f"Error: Target directory {DATA_DIR} does not exist. Create it and add files.")
        sys.exit(1)

    reader = SimpleDirectoryReader(input_dir=str(DATA_DIR), recursive=True)
    documents = reader.load_data()
    print(f"Loaded {len(documents)} document pages from {DATA_DIR}.")

    # Build index and persist to disk
    print("Computing vector embeddings and building index...")
    index = VectorStoreIndex.from_documents(documents)
    index.storage_context.persist(persist_dir=str(STORAGE_DIR))
    print(f"Index successfully cached to {STORAGE_DIR}.")

# 4. Create the query engine
query_engine = index.as_query_engine(similarity_top_k=2)

# 5. Execute an inquiry
query = "What is the refund policy for annual plans?"
print(f"\nUser Query: {query}")
response = query_engine.query(query)

# 6. Display synthesized answer and source node attributions
print("\n" + "=" * 50)
print("SYNTHESIZED ANSWER:")
print("=" * 50)
print(response.response)

print("\n" + "=" * 50)
print("VERIFIED SOURCE CITATIONS:")
print("=" * 50)
for idx, node in enumerate(response.source_nodes, 1):
    file_name = node.metadata.get("file_name", "Unknown File")
    page_label = node.metadata.get("page_label", "N/A")
    score = node.score if node.score is not None else 0.0
    print(f"[{idx}] Source: {file_name} (Page {page_label}) | Similarity Score: {score:.4f}")
    snippet = node.node.get_content()[:180].replace("\n", " ")
    print(f"    Excerpt: \"{snippet}...\"\n")
```

The first run prints that it is scanning the folder and saving the index. Later runs print that they found the saved index and load it from disk, without contacting OpenAI to embed anything. The [LlamaIndex guide to saving and loading](https://developers.llamaindex.ai/python/framework/module_guides/storing/save_load/) explains how this works.

---

Full explanation: [How to install LlamaIndex and build a script that answers questions about your files](https://analyticsmadesimple.com/tutorials/install-llamaindex-first-ask-my-folder-path/)
