# What does a vector database cost, and how much memory does it need?

> Companion code for [What does a vector database cost, and how much memory does it need?](https://analyticsmadesimple.com/tutorials/vector-database-cost-sizing-infrastructure-guide/) on Analytics Made Simple.

## Files
- [`03_vector_memory_sizing.py`](./03_vector_memory_sizing.py)

## How to run

`python3 03_vector_memory_sizing.py`

## Hands-on code: a vector sizing calculator

This script estimates the memory for a set of vectors and suggests where they could live. It needs only Python, and the thresholds for the suggestion are rough rules of thumb, so adjust them for your setup.

```python
BYTES_PER_NUMBER = {"float32": 4, "float16": 2, "int8": 1, "binary": 1 / 8}


def size_vectors(vector_count, dimensions=1536, precision="float32",
                 hnsw_m=16, metadata_bytes=300):
    """Estimate the memory a vector index needs, and the server memory to plan for."""
    gb = 1024 ** 3
    vectors_gb = vector_count * dimensions * BYTES_PER_NUMBER[precision] / gb
    # Rough graph cost: about 2 x M links per vector, 8 bytes each
    graph_gb = vector_count * hnsw_m * 2 * 8 / gb
    metadata_gb = vector_count * metadata_bytes / gb
    working_set_gb = vectors_gb + graph_gb + metadata_gb
    plan_ram_gb = working_set_gb / 0.70  # keep 30% free for everything else

    print(f"{vector_count:,} vectors, {dimensions} numbers each, {precision}")
    print(f"  vectors:      {vectors_gb:6.2f} GB")
    print(f"  graph links:  {graph_gb:6.2f} GB")
    print(f"  metadata:     {metadata_gb:6.2f} GB")
    print(f"  working set:  {working_set_gb:6.2f} GB")
    print(f"  plan for:     {plan_ram_gb:6.2f} GB of memory")

    if working_set_gb < 2:
        setup = "a library or sqlite-vec inside your app"
    elif working_set_gb < 32:
        setup = "pgvector or one vector database server"
    else:
        setup = "a large server with disk-backed storage, or a cluster"
    print(f"  suggested:    {setup}\n")


# A: 2 million vectors from a 3,072-number model, full precision
size_vectors(2_000_000, dimensions=3072, precision="float32")

# B: the same 2 million, shortened to 768 numbers and stored as 8-bit integers
size_vectors(2_000_000, dimensions=768, precision="int8")
```

In plain words: it multiplies out the raw vector size, adds an estimate for graph links and metadata, and divides by 0.7 to leave 30 percent free. Then it prints a suggested setup based on the working set. Running it prints:

Output shown in the post:

```text
2,000,000 vectors, 3072 numbers each, float32
  vectors:       22.89 GB
  graph links:    0.48 GB
  metadata:       0.56 GB
  working set:   23.92 GB
  plan for:      34.18 GB of memory
  suggested:    pgvector or one vector database server

2,000,000 vectors, 768 numbers each, int8
  vectors:        1.43 GB
  graph links:    0.48 GB
  metadata:       0.56 GB
  working set:    2.47 GB
  plan for:       3.52 GB of memory
  suggested:    pgvector or one vector database server
```

---

Full explanation: [What does a vector database cost, and how much memory does it need?](https://analyticsmadesimple.com/tutorials/vector-database-cost-sizing-infrastructure-guide/)
