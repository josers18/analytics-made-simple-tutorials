# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to share an AI model on your computer with other programs using llama-server (https://analyticsmadesimple.com/tutorials/server-mode-and-talking-to-it-like-an-api-light/)
# License: MIT

import os
from openai import OpenAI

# Connect to local llama-server instance
client = OpenAI(
    base_url="http://localhost:8080/v1",
    api_key="not-needed"  # llama-server does not enforce auth unless configured
)

def analyze_dataset_summary(summary_text: str):
    print("--- Dispatching Request to Local llama-server ---")

    # Standard streaming chat completion call
    stream = client.chat.completions.create(
        model="local-assistant",
        messages=[
            {"role": "system", "content": "You are a professional telemetry engineer. Summarize alerts concisely."},
            {"role": "user", "content": f"Analyze this log chunk:\n{summary_text}"}
        ],
        temperature=0.1,
        max_tokens=200,
        stream=True  # Enables Server-Sent Events (SSE) token streaming
    )

    print("Response: ", end="", flush=True)
    for chunk in stream:
        content = chunk.choices[0].delta.content or ""
        print(content, end="", flush=True)
    print("\n--- Completed ---")

if __name__ == "__main__":
    sample_log = "2026-11-13 04:12:01 CRITICAL: InfluxDB write buffer saturation at 98.4%. Packet drop rate: 14%."
    analyze_dataset_summary(sample_log)
