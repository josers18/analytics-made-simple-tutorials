# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to choose a managed vector database such as Pinecone, Weaviate, or Qdrant (https://analyticsmadesimple.com/tutorials/managed-vector-stores-pinecone-qdrant-weaviate-milvus-chroma/)
# License: MIT

import os

import numpy as np

DIM = 768
rng = np.random.default_rng(7)


def unit_vector():
    v = rng.standard_normal(DIM).astype(np.float32)
    return (v / np.linalg.norm(v)).tolist()


shipments = [
    {"id": 1, "status": "in_transit", "max_weight_lbs": 45000},
    {"id": 2, "status": "delivered", "max_weight_lbs": 42000},
    {"id": 3, "status": "in_transit", "max_weight_lbs": 30000},
]
vectors = {s["id"]: unit_vector() for s in shipments}
query = vectors[1]  # search with shipment 1's own vector


# ---------------------------------------------------------
# Qdrant: runs here in memory, no server needed
# ---------------------------------------------------------
def demo_qdrant():
    from qdrant_client import QdrantClient, models

    client = QdrantClient(":memory:")  # use QdrantClient(url=...) for a real server
    client.create_collection(
        collection_name="shipments",
        vectors_config=models.VectorParams(size=DIM, distance=models.Distance.COSINE),
    )
    client.upsert(
        collection_name="shipments",
        points=[
            models.PointStruct(id=s["id"], vector=vectors[s["id"]], payload=s)
            for s in shipments
        ],
    )
    hits = client.query_points(
        collection_name="shipments",
        query=query,
        limit=3,
        query_filter=models.Filter(must=[
            models.FieldCondition(key="status", match=models.MatchValue(value="in_transit")),
            models.FieldCondition(key="max_weight_lbs", range=models.Range(gte=40000)),
        ]),
    ).points
    print("Qdrant matches:")
    for hit in hits:
        print(f"  id {hit.id} score {hit.score:.3f} {hit.payload['status']}")


# ---------------------------------------------------------
# Pinecone: needs an account and an API key
# ---------------------------------------------------------
def demo_pinecone():
    api_key = os.environ.get("PINECONE_API_KEY")
    if not api_key:
        print("Pinecone skipped: set PINECONE_API_KEY to run it.")
        return
    from pinecone import Pinecone, ServerlessSpec

    pc = Pinecone(api_key=api_key)
    if not pc.has_index("shipments"):
        pc.create_index(
            name="shipments",
            dimension=DIM,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )
    index = pc.Index("shipments")
    index.upsert(
        vectors=[{"id": str(s["id"]), "values": vectors[s["id"]], "metadata": s} for s in shipments],
        namespace="ground-freight",
    )
    results = index.query(
        vector=query,
        top_k=3,
        namespace="ground-freight",
        include_metadata=True,
        filter={"status": {"$eq": "in_transit"}, "max_weight_lbs": {"$gte": 40000}},
    )
    print("Pinecone matches:")
    for match in results.matches:
        print(f"  id {match.id} score {match.score:.3f} {match.metadata['status']}")


demo_qdrant()
demo_pinecone()
