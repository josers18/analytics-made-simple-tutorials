# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Can your business use Zhipu's GLM AI models? Their licenses explained (https://analyticsmadesimple.com/tutorials/glm-open-weights-licenses-plain-english/)
# License: MIT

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
