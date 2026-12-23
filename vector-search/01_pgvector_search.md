# How to add vector search to the PostgreSQL database you already have with pgvector

> Companion code for [How to add vector search to the PostgreSQL database you already have with pgvector](https://analyticsmadesimple.com/tutorials/pgvector-pragmatic-vector-search-guide/) on Analytics Made Simple.

## Files
- [`01_pgvector_setup.sql`](./01_pgvector_setup.sql)
- [`01_pgvector_search.py`](./01_pgvector_search.py)

## How to run

Run `psql "$DATABASE_URL" -f 01_pgvector_setup.sql` on a test database with pgvector installed, then `pip install asyncpg numpy pgvector` and `python3 01_pgvector_search.py`.

## Hands-on code: the table and a filtered search

First, the SQL that creates a table of document sections with a vector column, an ordinary index for filtering by organization, and an HNSW index for the vectors:

```sql
-- =========================================================
-- STEP 1: Enable pgvector and create the schema
-- =========================================================
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE document_sections (
    id BIGSERIAL PRIMARY KEY,
    organization_id INT NOT NULL,
    document_id UUID NOT NULL,
    section_index INT NOT NULL,
    title TEXT NOT NULL,
    content_chunk TEXT NOT NULL,
    is_confidential BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    -- 1536-dimensional vector for standard OpenAI/modern embeddings
    embedding vector(1536) NOT NULL
);

-- Standard relational index for instant multi-tenant filtering
CREATE INDEX idx_doc_sections_tenant
ON document_sections(organization_id, is_confidential);

-- =========================================================
-- STEP 2: Configure memory and build the HNSW index
-- =========================================================
-- Allocate ample worker memory during index creation
SET maintenance_work_mem = '2GB';

-- Build HNSW index using cosine distance operator
CREATE INDEX idx_document_sections_embedding_hnsw
ON document_sections
USING hnsw (embedding vector_cosine_ops)
WITH (m = 16, ef_construction = 64);
```

Now a Python script that searches that table for one organization, using the `asyncpg` library and the `pgvector` add-on for Python. Install them with `pip install asyncpg pgvector numpy`, and set `DATABASE_URL` to your database's address, which works like a password-protected link to it.

```python
import asyncio
import os
import sys

import asyncpg
import numpy as np
from pgvector import Vector
from pgvector.asyncpg import register_vector

DATABASE_URL = os.environ.get("DATABASE_URL")  # e.g. postgresql://user:pass@localhost:5432/kb

SEARCH_SQL = """
    SELECT id, title, is_confidential,
           1 - (embedding <=> $1) AS cosine_similarity
    FROM document_sections
    WHERE organization_id = $2
      AND (is_confidential = FALSE OR $3)
    ORDER BY embedding <=> $1
    LIMIT $4
"""


async def search_documents(org_id, can_view_confidential, query_vector, limit=5):
    conn = await asyncpg.connect(DATABASE_URL)
    try:
        await register_vector(conn)
        async with conn.transaction():
            # Settings for this search only: a wider candidate list, and keep
            # scanning the index if the filters remove too many rows
            await conn.execute("SET LOCAL hnsw.ef_search = 100")
            await conn.execute("SET LOCAL hnsw.iterative_scan = strict_order")
            rows = await conn.fetch(
                SEARCH_SQL, Vector(query_vector), org_id, can_view_confidential, limit
            )
        for row in rows:
            print(f"[{row['cosine_similarity']:.3f}] {row['title']} "
                  f"(confidential: {row['is_confidential']})")
        return rows
    finally:
        await conn.close()


if __name__ == "__main__":
    if not DATABASE_URL:
        sys.exit("Set DATABASE_URL to your Postgres database first.")
    # A random stand-in; in a real app this comes from your embedding model
    query = np.random.default_rng(0).standard_normal(1536).astype(np.float32)
    query /= np.linalg.norm(query)
    asyncio.run(search_documents(org_id=104, can_view_confidential=True,
                                 query_vector=query.tolist()))
```

In plain words: the script connects, tells the driver how to send vectors, and runs the search inside a short transaction so its two settings apply to this search only. `hnsw.ef_search = 100` widens the candidate list for better recall, and `hnsw.iterative_scan` keeps the index scan going if the filters remove too many rows. The query keeps only one organization's rows, hides confidential ones unless the user may see them, and ranks the rest by cosine distance.

---

Full explanation: [How to add vector search to the PostgreSQL database you already have with pgvector](https://analyticsmadesimple.com/tutorials/pgvector-pragmatic-vector-search-guide/)
