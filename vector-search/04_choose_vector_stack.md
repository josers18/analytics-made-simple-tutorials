# How to choose a vector database setup for a side project or a company

> Companion code for [How to choose a vector database setup for a side project or a company](https://analyticsmadesimple.com/tutorials/choosing-vector-database-stack-side-project-vs-enterprise/) on Analytics Made Simple.

## Files
- [`04_choose_vector_stack.py`](./04_choose_vector_stack.py)

## How to run

`python3 04_choose_vector_stack.py`

## Hands-on code: a simple tier picker

This script turns a few facts about a project into a suggested tier and a short reason. It needs only Python. The thresholds are rules of thumb taken from the stages above, so change them to fit your team.

```python
def recommend_vector_stack(vector_count, searches_per_second, needs_transactions,
                           must_stay_in_own_network, team_runs_kubernetes, is_prototype):
    """Suggest a tier for storing vectors, with the reason, from a few project facts."""
    if is_prototype or vector_count < 100_000:
        return ("Tier 1: library inside your app (USearch, FAISS, or sqlite-vec)",
                "Small or experimental: no extra service to run.")

    if vector_count <= 15_000_000 and needs_transactions and searches_per_second <= 300:
        return ("Tier 2: PostgreSQL with pgvector",
                "Vectors sit next to your data, in the same transactions and backups.")

    if must_stay_in_own_network:
        engine = ("a Qdrant or Weaviate cluster on Kubernetes" if team_runs_kubernetes
                  else "a single Qdrant server with on-disk storage and compression")
        return (f"Tier 3: self-hosted, {engine}",
                "Large and must stay in your network, so you run the engine yourself.")

    return ("Tier 3: managed service (Pinecone, or a hosted open-source engine)",
            "Large, and the provider runs the servers for you.")


projects = {
    "Internal policy assistant, 40,000 chunks": (40_000, 2, False, False, False, False),
    "Business app with strict permissions, 2 million chunks": (2_000_000, 45, True, False, False, False),
    "Product search, 35 million items, own network only": (35_000_000, 1500, False, True, True, False),
}

for name, facts in projects.items():
    tier, reason = recommend_vector_stack(*facts)
    print(name)
    print(f"  {tier}")
    print(f"  Why: {reason}\n")
```

In plain words: small or experimental projects get a library. Medium projects that need transactions and modest traffic get pgvector. Large projects that must stay in your own network get a self-hosted engine, a cluster if your team runs Kubernetes and a single server if not. Everything else gets a managed service. Running it prints:

Output shown in the post:

```text
Internal policy assistant, 40,000 chunks
  Tier 1: library inside your app (USearch, FAISS, or sqlite-vec)
  Why: Small or experimental: no extra service to run.

Business app with strict permissions, 2 million chunks
  Tier 2: PostgreSQL with pgvector
  Why: Vectors sit next to your data, in the same transactions and backups.

Product search, 35 million items, own network only
  Tier 3: self-hosted, a Qdrant or Weaviate cluster on Kubernetes
  Why: Large and must stay in your network, so you run the engine yourself.
```

---

Full explanation: [How to choose a vector database setup for a side project or a company](https://analyticsmadesimple.com/tutorials/choosing-vector-database-stack-side-project-vs-enterprise/)
