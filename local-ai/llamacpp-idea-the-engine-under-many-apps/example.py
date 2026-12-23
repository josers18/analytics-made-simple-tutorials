# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is llama.cpp, and why do so many local AI apps use it? (https://analyticsmadesimple.com/tutorials/llamacpp-idea-the-engine-under-many-apps/)
# License: MIT

import time
from openai import OpenAI

# Connect to native llama-server listening on localhost port 8080
client = OpenAI(
    base_url="http://127.0.0.1:8080/v1",
    api_key="not-required"
)

# Define an enterprise compliance prompt
audit_text = """
Supplier Agreement - Vendor ID 9842
Section 14.3: Customer data may be retained on vendor development servers for up to 90 days
post-contract termination for algorithmic performance validation and internal model tuning.
Section 14.4: Vendor shall notify Customer of confirmed data breaches within 45 business days.
"""

system_prompt = (
    "You are a corporate data governance officer. Analyze the contract text strictly for "
    "compliance violations regarding data retention and breach notification timelines. "
    "Highlight unacceptable risks in concise bullet points."
)

print("Connecting to native llama-server...")
start_time = time.time()
token_count = 0

response_stream = client.chat.completions.create(
    model="default",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Review this text:\n{audit_text}"}
    ],
    temperature=0.1,
    stream=True
)

for chunk in response_stream:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)
        token_count += 1

total_time = time.time() - start_time
speed = token_count / total_time if total_time > 0 else 0
print(f"\n\nPerformance: {token_count} tokens generated in {total_time:.2f}s ({speed:.1f} tokens/sec)")
