# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What are Hugging Face Spaces? Try and share AI demos without code (https://analyticsmadesimple.com/tutorials/hugging-face-spaces-try-share-ai-demos-without-code/)
# License: MIT

import spaces
from transformers import pipeline

# Loads at startup on the CPU
pipe = pipeline("text-generation", model="Qwen/Qwen3.5-0.8B")


@spaces.GPU(duration=60)  # borrow a GPU from the shared pool for up to 60 seconds
def generate(prompt):
    return pipe(prompt, max_new_tokens=256)[0]["generated_text"]
