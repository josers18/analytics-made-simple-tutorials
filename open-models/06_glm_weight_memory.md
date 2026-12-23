# Can your business use Zhipu's GLM AI models? Their licenses explained

> Companion code for [Can your business use Zhipu's GLM AI models? Their licenses explained](https://analyticsmadesimple.com/tutorials/glm-open-weights-licenses-plain-english/) on Analytics Made Simple.

## Files
- [`06_glm_weight_memory.py`](./06_glm_weight_memory.py)

## How to run

`python3 06_glm_weight_memory.py`

## How much hardware does each model need?

Small GLM models fit on one graphics card, and the flagships need several linked together. Start with simple arithmetic: memory for the weights is roughly the number of parameters times the bytes stored for each one. Storing numbers at lower precision, called quantization, shrinks that. The script below does the arithmetic for four GLM models. It needs only Python.

```python
# Rough memory needed just to hold a model's weights.
# Parameter counts are from each model's Hugging Face page (October 3, 2026).
MODELS = {
    "GLM-OCR": 1.3e9,
    "GLM-4.7-Flash": 31.2e9,
    "GLM-5.3-Flash": 321e9,
    "GLM-5.3": 753e9,
}
BYTES_PER_PARAMETER = {"16-bit": 2, "8-bit": 1, "4-bit": 0.5}

for name, params in MODELS.items():
    sizes = ", ".join(f"{fmt} {params * b / 1e9:,.1f} GB"
                      for fmt, b in BYTES_PER_PARAMETER.items())
    print(f"{name:14} {sizes}")
```

Running it prints:

Output shown in the post:

```text
GLM-OCR        16-bit 2.6 GB, 8-bit 1.3 GB, 4-bit 0.7 GB
GLM-4.7-Flash  16-bit 62.4 GB, 8-bit 31.2 GB, 4-bit 15.6 GB
GLM-5.3-Flash  16-bit 642.0 GB, 8-bit 321.0 GB, 4-bit 160.5 GB
GLM-5.3        16-bit 1,506.0 GB, 8-bit 753.0 GB, 4-bit 376.5 GB
```

---

Full explanation: [Can your business use Zhipu's GLM AI models? Their licenses explained](https://analyticsmadesimple.com/tutorials/glm-open-weights-licenses-plain-english/)
