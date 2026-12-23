# What is Qwen-Coder? Alibaba's AI models for writing code

> Companion code for [What is Qwen-Coder? Alibaba's AI models for writing code](https://analyticsmadesimple.com/tutorials/qwen-code-agent-variants-plain-english/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs a newer `transformers` install and the model it names.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## How tokenizers handle code

You can measure the difference yourself. The script below counts the tokens for the same short function with three tokenizers: GPT-2’s from 2019, the general Qwen3.5 model’s, and Qwen3-Coder’s. Install the library first with `pip install transformers`; it downloads only the small tokenizer files, not the models.

```python
from transformers import AutoTokenizer

code = '''def get_customer_transaction_v2_by_id(customer_id: int) -> dict:
    """Return one customer's latest transaction."""
    query = """
        SELECT order_id, shipped_at, total_usd
        FROM transactions
        WHERE customer_id = %s
        ORDER BY shipped_at DESC
        LIMIT 1
    """
    with connect() as conn:
        return conn.execute(query, (customer_id,)).fetchone()
'''

for name in ["openai-community/gpt2", "Qwen/Qwen3.5-9B", "Qwen/Qwen3-Coder-30B-A3B-Instruct"]:
    tok = AutoTokenizer.from_pretrained(name)
    ids = tok.encode(code, add_special_tokens=False)
    eight = tok.tokenize("        ")
    print(f"{name}: {len(ids)} tokens for the snippet; 8 spaces -> {len(eight)} token(s)")
```

We ran it on October 5, 2026, and it printed:

Output shown in the post:

```text
openai-community/gpt2: 160 tokens for the snippet; 8 spaces -> 8 token(s)
Qwen/Qwen3.5-9B: 94 tokens for the snippet; 8 spaces -> 1 token(s)
Qwen/Qwen3-Coder-30B-A3B-Instruct: 88 tokens for the snippet; 8 spaces -> 1 token(s)
```

---

Full explanation: [What is Qwen-Coder? Alibaba's AI models for writing code](https://analyticsmadesimple.com/tutorials/qwen-code-agent-variants-plain-english/)
