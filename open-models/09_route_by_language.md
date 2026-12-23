# Is Zhipu's GLM a good everyday AI model for you?

> Companion code for [Is Zhipu's GLM a good everyday AI model for you?](https://analyticsmadesimple.com/tutorials/when-glm-is-a-good-default-for-you/) on Analytics Made Simple.

## Files
- [`09_route_by_language.py`](./09_route_by_language.py)

## How to run

`python3 09_route_by_language.py`

## Can you use more than one model?

Yes, and many teams should. A small routing step sends each request to the model that suits it. The script below routes by how much of the text is Chinese, Japanese, or Korean. The model names are examples, and it needs only Python.

```python
# Route each request by how much of it is Chinese, Japanese, or Korean text.
# The model names are examples; set them to what your team has tested.
def cjk_share(text):
    """Share of characters in common Chinese, Japanese, or Korean ranges."""
    cjk = sum(1 for ch in text if "一" <= ch <= "鿿"
              or "぀" <= ch <= "ヿ" or "가" <= ch <= "힯")
    letters = sum(1 for ch in text if not ch.isspace())
    return cjk / letters if letters else 0.0


def pick_model(text, task):
    if task == "polished English copy":
        return "your tested English-writing model"
    if cjk_share(text) > 0.3:
        return "glm-5.3-flash"
    return "your current default"


samples = [
    ("温度范围为零下十度至四十度", "extract specs"),
    ("Please summarize the attached meeting notes.", "summary"),
    ("Launch email for US customers", "polished English copy"),
]
for text, task in samples:
    print(f"{cjk_share(text):4.0%}  {task:22} -> {pick_model(text, task)}")
```

Running it prints:

Output shown in the post:

```text
100%  extract specs          -> glm-5.3-flash
  0%  summary                -> your current default
  0%  polished English copy  -> your tested English-writing model
```

---

Full explanation: [Is Zhipu's GLM a good everyday AI model for you?](https://analyticsmadesimple.com/tutorials/when-glm-is-a-good-default-for-you/)
