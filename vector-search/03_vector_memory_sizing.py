# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What does a vector database cost, and how much memory does it need? (https://analyticsmadesimple.com/tutorials/vector-database-cost-sizing-infrastructure-guide/)
# License: MIT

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
