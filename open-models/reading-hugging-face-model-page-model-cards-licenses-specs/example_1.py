# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to read a Hugging Face model page before you download a model (https://analyticsmadesimple.com/tutorials/reading-hugging-face-model-page-model-cards-licenses-specs/)
# License: MIT

from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen3-Coder-30B-A3B-Instruct")

messages = [
    {"role": "system", "content": "You are a helpful assistant for a small bakery."},
    {"role": "user", "content": "List three ways to keep bread fresh."},
]

# Format the conversation exactly the way this model was trained to read it
prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
print(prompt)
