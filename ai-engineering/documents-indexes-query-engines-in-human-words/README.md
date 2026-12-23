# How LlamaIndex organizes your documents into nodes, indexes, and query engines

> Companion code for [How LlamaIndex organizes your documents into nodes, indexes, and query engines](https://analyticsmadesimple.com/tutorials/documents-indexes-query-engines-in-human-words/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Building Nodes and a query engine by hand

The script below builds a Document with its own details, splits it into Nodes, checks a Node's link back to its source, and asks a question using the `tree_summarize` answer mode. It needs LlamaIndex installed and an OpenAI API key, the password-like key that lets a program use OpenAI's models, because LlamaIndex uses those models by default.

```python
# Needs: pip install llama-index, and an OPENAI_API_KEY set in your environment
# (LlamaIndex uses OpenAI's models by default for embeddings and answers).
from llama_index.core import Document, VectorStoreIndex, get_response_synthesizer
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.retrievers import VectorIndexRetriever
from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.schema import NodeRelationship

# 1. Create a Document with custom business metadata
lease_text = (
    "Section 19.4: Assignment and Subletting. Tenant shall not assign this Lease or "
    "sublet the Premises or any portion thereof without the prior written consent of Landlord, "
    "which consent may be withheld in Landlord's sole and absolute discretion. Any attempted "
    "assignment or sublease without such consent shall be null, void, and constitute a non-curable default."
)

doc = Document(
    text=lease_text,
    metadata={
        "document_id": "LEASE-COMM-2026-99",
        "jurisdiction": "Illinois",
        "property_type": "Commercial Warehouse",
        "effective_year": 2026
    }
)

# Keep the internal ID out of the text that gets embedded, so it does not affect search
doc.excluded_embed_metadata_keys = ["document_id"]

# 2. Partition Document into Nodes using a custom SentenceSplitter
splitter = SentenceSplitter(chunk_size=128, chunk_overlap=20)
nodes = splitter.get_nodes_from_documents([doc])

print(f"Created {len(nodes)} structured Node(s).")
print(f"Parent Document ID: {nodes[0].relationships[NodeRelationship.SOURCE].node_id}")

# 3. Build the VectorStoreIndex over the structured Nodes
index = VectorStoreIndex(nodes)

# 4. Decouple Retriever from Response Synthesizer
retriever = VectorIndexRetriever(index=index, similarity_top_k=1)
response_synthesizer = get_response_synthesizer(response_mode="tree_summarize")

# 5. Assemble custom Query Engine
query_engine = RetrieverQueryEngine(
    retriever=retriever,
    response_synthesizer=response_synthesizer
)

# 6. Execute query
response = query_engine.query("Can the tenant sublease the warehouse space without landlord approval?")

print("\n--- Model Response ---")
print(response.response)

print("\n--- Source Node Verification ---")
for node in response.source_nodes:
    print(f"Node ID: {node.node.node_id[:8]}... | Score: {node.score:.4f}")
    print(f"Metadata: {node.node.metadata}")
```

Running it prints how many Nodes were created, the source each Node points to, the answer, and the details attached to the passage it used. The table below explains each part of the output.

---

Full explanation: [How LlamaIndex organizes your documents into nodes, indexes, and query engines](https://analyticsmadesimple.com/tutorials/documents-indexes-query-engines-in-human-words/)
