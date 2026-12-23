# How to share an AI model on your computer with other programs using llama-server

> Companion code for [How to share an AI model on your computer with other programs using llama-server](https://analyticsmadesimple.com/tutorials/server-mode-and-talking-to-it-like-an-api-light/) on Analytics Made Simple.

## Files
- [`02_start_server.sh`](./02_start_server.sh)
- [`02_test_request.sh`](./02_test_request.sh)
- [`02_stream_client.py`](./02_stream_client.py)
- [`02_llama-server.service`](./02_llama-server.service)

## How to run

Install llama.cpp, put the model file in `~/models`, run `bash 02_start_server.sh`, then `bash 02_test_request.sh` or `pip install openai && python3 02_stream_client.py`. The start script listens on your whole network (`--host 0.0.0.0`) with no key, so use `127.0.0.1` unless other machines need it.

## Starting llama-server: the settings that matter

Starting llama-server means telling it a few things. Where your model file lives. Which network port to listen on. How much work to hand your graphics card, and how many people it should serve at once. It shares its core settings with llama-cli, plus a few settings just for running as a server.

```bash
# Launch production llama-server microservice
llama-server \
    -m ~/models/Qwen3.5-9B-Q4_K_M.gguf \
    --host 0.0.0.0 \
    --port 8080 \
    -c 8192 \
    -ngl 99 \
    -np 4 \
    --cont-batching \
    -rea off \
    --alias "local-assistant"
```

Here's what each of those extra settings does:

## Talking to it like a cloud API

Test it right away with a standard command-line request from any terminal.

```bash
# Test the OpenAI-compatible chat completions endpoint
curl http://localhost:8080/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
        "model": "local-assistant",
        "messages": [
            {"role": "system", "content": "You are a concise data analyst."},
            {"role": "user", "content": "In two sentences, why does an AI model server handle several requests at once instead of one after another?"}
        ],
        "temperature": 0.2,
        "max_tokens": 150
    }'
```

We ran this against llama.cpp build b11398 on October 4, 2026. The server sent back a reply in the same format a paid service uses. We shortened it here, since the full reply also has timing details:

## Using it from Python with no extra library

Because llama-server speaks the same language as OpenAI's service, you don't need any special local-AI library to use it from Python. Just use the official openai package, and point base_url at your own machine instead:

```python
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
```

Notice how clean this setup is. Your application only depends on a standard, well-tested protocol, while your model runs as its own separate, compiled program. Say you want some requests to go to the cloud and others to stay on your own hardware, depending on how sensitive the data is. A single if-statement that swaps the web address handles that switch.

## Running it properly, as a real service

In production, an AI server shouldn't live inside a terminal window someone forgot to close. It should be managed by your operating system's own service manager, so it restarts automatically after a reboot, keeps clean logs, and recovers on its own if it crashes. Here's a working service definition for running llama-server on Ubuntu or Debian.

```ini
# /etc/systemd/system/llama-server.service
[Unit]
Description=llama.cpp Native Inference Server Microservice
After=network.target

[Service]
Type=simple
User=llama
Group=llama
WorkingDirectory=/opt/models
ExecStart=/usr/local/bin/llama-server \
    -m /opt/models/Qwen3.5-9B-Q4_K_M.gguf \
    --host 0.0.0.0 \
    --port 8080 \
    -c 16384 \
    -ngl 99 \
    -np 4 \
    --cont-batching \
    -rea off \
    --log-file /var/log/llama-server.log

Restart=always
RestartSec=5s
LimitNOFILE=65535

[Install]
WantedBy=multi-user.target
```

To turn it on.

```bash
# Reload systemd configuration and enable service
sudo systemctl daemon-reload
sudo systemctl enable llama-server
sudo systemctl start llama-server

# Check real-time service status
sudo systemctl status llama-server
```

These commands tell the system to reload its service settings, set llama-server to start whenever the computer boots, start it now, and then show whether it is running. The last command is the one to come back to whenever the server seems down.

---

Full explanation: [How to share an AI model on your computer with other programs using llama-server](https://analyticsmadesimple.com/tutorials/server-mode-and-talking-to-it-like-an-api-light/)
