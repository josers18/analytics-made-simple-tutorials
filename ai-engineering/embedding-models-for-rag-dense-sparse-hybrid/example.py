# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to combine meaning search and keyword search for better AI document search (https://analyticsmadesimple.com/tutorials/embedding-models-for-rag-dense-sparse-hybrid/)
# License: MIT

def reciprocal_rank_fusion(
    dense_rankings: list[str],
    sparse_rankings: list[str],
    k: int = 60
) -> list[tuple[str, float]]:
    scores = {}

    # Process dense semantic rankings
    for rank, doc_id in enumerate(dense_rankings, 1):
        scores[doc_id] = scores.get(doc_id, 0.0) + (1.0 / (k + rank))

    # Process sparse lexical rankings
    for rank, doc_id in enumerate(sparse_rankings, 1):
        scores[doc_id] = scores.get(doc_id, 0.0) + (1.0 / (k + rank))

    sorted_results = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return sorted_results

# Query: "Requirements for third-party business disclosures under Cal. Civ. Code § 1798.100"
# Dense semantic search results (finds general privacy concepts)
dense_results = [
    "Doc_A: Consumer Privacy Rights Overview",
    "Doc_B: Third-Party Data Sharing Guidelines",
    "Doc_C: California Civ Code Section 1798.100 Statute",
    "Doc_D: GDPR International Transfer Rules"
]

# Sparse BM25 search results (finds exact alphanumeric statute matches)
sparse_results = [
    "Doc_C: California Civ Code Section 1798.100 Statute",
    "Doc_E: California Civil Code Historical Archive",
    "Doc_B: Third-Party Data Sharing Guidelines",
    "Doc_F: State Regulatory Disclosure Index"
]

fused_rankings = reciprocal_rank_fusion(dense_results, sparse_results, k=60)

print(f"{'Document ID':<45} | {'RRF Score':<12} | {'Rank'}")
print("-" * 65)
for pos, (doc, score) in enumerate(fused_rankings, 1):
    print(f"{doc:<45} | {score:.5f}    | #{pos}")
