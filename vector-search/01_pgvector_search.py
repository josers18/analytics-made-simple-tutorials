# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to add vector search to the PostgreSQL database you already have with pgvector (https://analyticsmadesimple.com/tutorials/pgvector-pragmatic-vector-search-guide/)
# License: MIT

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
