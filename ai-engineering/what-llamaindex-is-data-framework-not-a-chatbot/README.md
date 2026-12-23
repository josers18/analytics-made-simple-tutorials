# What Is LlamaIndex? The Data Framework for Connecting LLMs to Your Files

> Companion code for [What Is LlamaIndex? The Data Framework for Connecting LLMs to Your Files](https://analyticsmadesimple.com/tutorials/what-llamaindex-is-data-framework-not-a-chatbot/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs an API key.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Your first LlamaIndex script

A short Python script can load a folder of files, build an index, and answer a question while showing which files the answer came from. Before you run it, install LlamaIndex with `pip install llama-index`, set an OpenAI API key, the secret code that links your code to your account (LlamaIndex uses OpenAI's models by default, so this costs a small amount per run), and put a few text or PDF files in a folder called `company_handbook`.

```python
import os
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex

# Needs: pip install llama-index, an OPENAI_API_KEY in your environment,
# and a folder named company_handbook with a few text or PDF files in it.
if not os.environ.get("OPENAI_API_KEY"):
    raise SystemExit("Set OPENAI_API_KEY first; LlamaIndex uses OpenAI by default.")

# 1. Load every file in the folder as Document objects
documents = SimpleDirectoryReader("./company_handbook").load_data()
print(f"Loaded {len(documents)} documents.")

# 2. Build the index (this splits the documents into Nodes and embeds them)
index = VectorStoreIndex.from_documents(documents)

# 3. Create a query engine that retrieves the 2 closest Nodes
query_engine = index.as_query_engine(similarity_top_k=2)

# 4. Ask a question in plain language
response = query_engine.query("How many days ahead must I request vacation?")

# 5. Print the answer and the files it came from
print("\n--- Answer ---")
print(response.response)

print("\n--- Sources ---")
for idx, node in enumerate(response.source_nodes, 1):
    file_name = node.metadata.get("file_name", "Unknown")
    score = node.score if node.score is not None else 0.0
    print(f"[{idx}] {file_name} | similarity {score:.4f}")
```

The script prints how many files it loaded, the answer, and the files the answer was drawn from. The last part is what makes this different from a plain chat reply: you can open those files and check the answer yourself. By default the query engine retrieves the 2 closest passages, which is why the script sets `similarity_top_k=2` explicitly.

---

Full explanation: [What Is LlamaIndex? The Data Framework for Connecting LLMs to Your Files](https://analyticsmadesimple.com/tutorials/what-llamaindex-is-data-framework-not-a-chatbot/)
