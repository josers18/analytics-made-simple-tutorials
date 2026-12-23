# AI vision models vs classic OCR: which to use for reading documents

> Companion code for [AI vision models vs classic OCR: which to use for reading documents](https://analyticsmadesimple.com/tutorials/llm-vision-vs-classic-ocr-comparison/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A working example of a hybrid router in Python

The short Python program below shows the routing decision for four made-up invoices. Each one holds what a classic OCR engine might return. It needs nothing beyond Python.

```python
# Decide which invoices can be saved and which need a second look.
# Each result is what a classic OCR engine might return; the values are made up for practice.
CONFIDENCE_CUTOFF = 0.90

invoices = [
    {"id": "A-101", "subtotal": 100.00, "tax": 8.25, "total": 108.25, "lowest_confidence": 0.97,
     "handwritten": False},
    {"id": "A-102", "subtotal": 240.00, "tax": 19.80, "total": 295.80, "lowest_confidence": 0.95,
     "handwritten": False},
    {"id": "A-103", "subtotal": 56.10, "tax": 4.63, "total": 60.73, "lowest_confidence": 0.41,
     "handwritten": False},
    {"id": "A-104", "subtotal": None, "tax": None, "total": None, "lowest_confidence": 0.20,
     "handwritten": True},
]


def decide(inv):
    if inv["handwritten"]:
        return "send to a vision model, then a person checks it"
    if inv["lowest_confidence"] < CONFIDENCE_CUTOFF:
        return "low confidence: crop the unclear part and check it"
    if round(inv["subtotal"] + inv["tax"], 2) != inv["total"]:
        return "numbers do not add up: send to a person"
    return "save"


for inv in invoices:
    print(f"{inv['id']}: {decide(inv)}")
```

Running it prints:

Output shown in the post:

```text
A-101: save
A-102: numbers do not add up: send to a person
A-103: low confidence: crop the unclear part and check it
A-104: send to a vision model, then a person checks it
```

---

Full explanation: [AI vision models vs classic OCR: which to use for reading documents](https://analyticsmadesimple.com/tutorials/llm-vision-vs-classic-ocr-comparison/)
