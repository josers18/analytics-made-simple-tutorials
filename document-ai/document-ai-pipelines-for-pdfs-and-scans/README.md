# How to get clean text out of PDFs and scanned documents with AI

> Companion code for [How to get clean text out of PDFs and scanned documents with AI](https://analyticsmadesimple.com/tutorials/document-ai-pipelines-for-pdfs-and-scans/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs the `fitz` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A hands-on example: building a layout-aware extractor in Python

The first step is a small utility that inspects each incoming PDF page and works out whether it holds native text, a scanned image, or a risky "sandwich" layer that needs closer checking.

```python
import fitz # PyMuPDF
from typing import Dict, Any

def inspect_pdf_page_type(doc: fitz.Document, page_num: int) -> Dict[str, Any]:
    # Analyzes a PDF page to detect vector text vs scanned raster images
    page = doc[page_num]
    text = page.get_text().strip()
    image_list = page.get_images(full=True)

    char_count = len(text)
    image_count = len(image_list)
    page_rect = page.rect
    total_area = page_rect.width * page_rect.height

    # Calculate coverage of embedded raster images
    covered_image_area = 0.0
    for img_info in image_list:
        xref = img_info[0]
        for img_rect in page.get_image_rects(xref):
            covered_image_area += img_rect.width * img_rect.height

    coverage_ratio = covered_image_area / total_area if total_area > 0 else 0.0

    if char_count > 150 and coverage_ratio < 0.20:
        page_type = "digital_native_vector"
    elif char_count < 30 and image_count > 0:
        page_type = "scanned_raster_bitmap"
    elif char_count >= 30 and coverage_ratio > 0.60:
        page_type = "sandwich_pdf"
    else:
        page_type = "hybrid_mixed_content"

    return {
        "page_number": page_num + 1,
        "page_type": page_type,
        "char_count": char_count,
        "image_count": image_count,
        "image_coverage_ratio": round(coverage_ratio, 3)
    }

# Example execution across a multi-page document
doc = fitz.open("sample_regulatory_filing.pdf")
for p in range(len(doc)):
    metadata = inspect_pdf_page_type(doc, p)
    print(f"Page {metadata['page_number']}: Type={metadata['page_type']}, Chars={metadata['char_count']}, ImageCoverage={metadata['image_coverage_ratio']}")
```

Once we've identified the digital-native pages, we can extract their text while strictly respecting spatial reading order and pulling tables out separately. The code below uses `pdfplumber` to find table boundaries first, extract them as clean structured data, and then read the remaining text column by column.

---

Full explanation: [How to get clean text out of PDFs and scanned documents with AI](https://analyticsmadesimple.com/tutorials/document-ai-pipelines-for-pdfs-and-scans/)
