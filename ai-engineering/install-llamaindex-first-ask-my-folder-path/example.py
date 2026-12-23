# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to install LlamaIndex and build a script that answers questions about your files (https://analyticsmadesimple.com/tutorials/install-llamaindex-first-ask-my-folder-path/)
# License: MIT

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
