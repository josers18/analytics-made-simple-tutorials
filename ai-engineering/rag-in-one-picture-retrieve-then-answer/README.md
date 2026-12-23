# What is RAG? How AI answers questions from your own documents

> Companion code for [What is RAG? How AI answers questions from your own documents](https://analyticsmadesimple.com/tutorials/rag-in-one-picture-retrieve-then-answer/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Vector embeddings and semantic search in plain English

The short Python example below shows this idea in a few lines of code. It ranks documents by meaning instead of by matching words:

```python
import math

def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot_product / (norm_a * norm_b)

# Simulated 4-dimensional semantic embeddings for corporate documents
# Dimension axes: [Finance/Expense, Travel/Logistics, Engineering/Code, Human Resources]
document_corpus = {
    "Doc 1: Expense Policy 2026": [0.92, 0.88, 0.05, 0.31],
    "Doc 2: Travel Booking Guide": [0.65, 0.95, 0.02, 0.15],
    "Doc 3: PostgreSQL Migration": [0.08, 0.01, 0.98, 0.04],
    "Doc 4: Remote Work Equipment": [0.78, 0.20, 0.35, 0.82]
}

# User query: "How much can I spend on dinner during business travel?"
query_vector = [0.89, 0.91, 0.04, 0.22]

results = []
for doc_name, doc_vec in document_corpus.items():
    score = cosine_similarity(query_vector, doc_vec)
    results.append((doc_name, score))

results.sort(key=lambda x: x[1], reverse=True)

print(f"{'Document Title':<30} | {'Cosine Similarity Score':<25}")
print("-" * 58)
for title, score in results:
    print(f"{title:<30} | {score:.4f}")
```

Running this script measures how closely the question lines up with each document chunk in the company's knowledge base. Here is the output it produces:

---

Full explanation: [What is RAG? How AI answers questions from your own documents](https://analyticsmadesimple.com/tutorials/rag-in-one-picture-retrieve-then-answer/)
