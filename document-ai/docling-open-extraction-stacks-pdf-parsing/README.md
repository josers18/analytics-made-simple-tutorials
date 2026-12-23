# How to extract text from PDFs on your own computer with Docling

> Companion code for [How to extract text from PDFs on your own computer with Docling](https://analyticsmadesimple.com/tutorials/docling-open-extraction-stacks-pdf-parsing/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs the `docling` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Convert a PDF with Docling

The previous post explained why splitting a document into equal-sized pieces breaks search, because it cuts tables apart and loses headings. Docling includes HybridChunker, which splits by the document’s real structure. The function below uses it and keeps the heading path with each piece.

```python
from docling.chunking import HybridChunker
from typing import List, Dict, Any

def generate_layout_aware_rag_chunks(docling_document, max_tokens: int = 512) -> List[Dict[str, Any]]:
    # Chunks a DoclingDocument while strictly preserving tables and heading context
    chunker = HybridChunker(
        max_tokens=max_tokens,
        merge_peers=True # Merges short sequential paragraphs under the same heading
    )

    chunk_iter = chunker.chunk(docling_document)
    formatted_chunks = []

    for idx, chunk in enumerate(chunk_iter):
        # Extract contextual breadcrumb metadata
        headings = chunk.meta.headings if hasattr(chunk.meta, 'headings') else []
        breadcrumb_path = " > ".join(headings) if headings else "Root Document"

        # Determine source page numbers
        pages = list(set([item.prov[0].page_no for item in chunk.meta.doc_items if item.prov]))
        primary_page = pages[0] if pages else 1

        formatted_chunks.append({
            "chunk_id": f"chunk_{idx + 1}",
            "primary_page": primary_page,
            "breadcrumb": breadcrumb_path,
            "text": chunk.text,
            "token_count": len(chunk.text.split()), # Approximate token count
            "has_table": any(item.label == "table" for item in chunk.meta.doc_items)
        })

    print(f"Generated {len(formatted_chunks)} layout-aware chunks for vector indexing.")
    return formatted_chunks

# Example execution workflow:
# results = process_document_locally("sample_patent_filing.pdf")
# chunks = generate_layout_aware_rag_chunks(results["document_object"])
# for c in chunks[:3]:
#     print(f"[{c['chunk_id']}] Page {c['primary_page']} | {c['breadcrumb']}")
#     print(c['text'][:150] + "...\n")
```

When this runs, tables stay whole, each piece carries the headings above it, and columns come out in reading order. These code examples need Docling installed and a PDF to convert, so run them on your own machine.

---

Full explanation: [How to extract text from PDFs on your own computer with Docling](https://analyticsmadesimple.com/tutorials/docling-open-extraction-stacks-pdf-parsing/)
