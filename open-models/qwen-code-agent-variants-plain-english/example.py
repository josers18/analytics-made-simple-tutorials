# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is Qwen-Coder? Alibaba's AI models for writing code (https://analyticsmadesimple.com/tutorials/qwen-code-agent-variants-plain-english/)
# License: MIT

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
