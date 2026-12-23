# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Do you need a vector database for AI search, or is a vector library enough? (https://analyticsmadesimple.com/tutorials/vector-database-or-library-guide/)
# License: MIT

import os
import time

import numpy as np
from usearch.index import Index

DIMENSIONS = 768
rng = np.random.default_rng(42)


def random_unit_vectors(count):
    """Random vectors scaled to length 1, so cosine similarity is a dot product."""
    vectors = rng.standard_normal((count, DIMENSIONS)).astype(np.float32)
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


query = random_unit_vectors(1)[0]

# 1. Plain NumPy: compare the query with every vector (10,000 of them)
small = random_unit_vectors(10_000)
start = time.perf_counter()
scores = small @ query
top5 = np.argsort(-scores)[:5]
print(f"NumPy, 10,000 vectors: {(time.perf_counter() - start) * 1000:.2f} ms, top ids {top5.tolist()}")

# 2. Embedded library: build a USearch index over 50,000 vectors
large = random_unit_vectors(50_000)
index = Index(ndim=DIMENSIONS, metric="cos", dtype="f32")
start = time.perf_counter()
index.add(np.arange(len(large)), large)
print(f"USearch build, 50,000 vectors: {time.perf_counter() - start:.1f} s")

index.save("manuals.usearch")  # saved to disk so a restart does not lose it
start = time.perf_counter()
matches = index.search(query, 5)
print(f"USearch search: {(time.perf_counter() - start) * 1000:.3f} ms, top ids {matches.keys.tolist()}")

# 3. Vector database: the same search through Pinecone, if you have an index
api_key = os.environ.get("PINECONE_API_KEY")
host = os.environ.get("PINECONE_INDEX_HOST")
if not (api_key and host):
    print("Pinecone part skipped: set PINECONE_API_KEY and PINECONE_INDEX_HOST to run it.")
else:
    from pinecone import Pinecone

    db = Pinecone(api_key=api_key).Index(host=host)
    db.upsert(
        vectors=[{
            "id": "manual_412",
            "values": query.tolist(),
            "metadata": {"product_line": "valves", "public": True},
        }],
        namespace="manuals",
    )
    start = time.perf_counter()
    results = db.query(
        vector=query.tolist(),
        top_k=5,
        namespace="manuals",
        filter={"product_line": {"$eq": "valves"}, "public": {"$eq": True}},
        include_metadata=True,
    )
    print(f"Pinecone query: {(time.perf_counter() - start) * 1000:.1f} ms")
    for match in results.matches:
        print(f"  {match.id} score {match.score:.3f} {match.metadata}")
