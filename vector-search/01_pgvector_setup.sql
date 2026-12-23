-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to add vector search to the PostgreSQL database you already have with pgvector (https://analyticsmadesimple.com/tutorials/pgvector-pragmatic-vector-search-guide/)
-- License: MIT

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
