# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What Is LlamaIndex? The Data Framework for Connecting LLMs to Your Files (https://analyticsmadesimple.com/tutorials/what-llamaindex-is-data-framework-not-a-chatbot/)
# License: MIT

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
