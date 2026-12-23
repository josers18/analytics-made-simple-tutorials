# n8n for beginners: run it yourself or use n8n Cloud?

> Companion code for [n8n for beginners: run it yourself or use n8n Cloud?](https://analyticsmadesimple.com/tutorials/n8n-from-zero-self-hosted-vs-cloud/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Hands-on code: checking that n8n is up

When you self-host, you also watch it. This short Python script checks that n8n is reachable and, if you give it an API key (a secret code that proves which account a program belongs to), counts how many workflows are switched on. Create the key in n8n under Settings, then n8n API, and set it as `N8N_API_KEY`.

```python
import os
import sys

import requests

N8N_HOST = os.environ.get("N8N_HOST", "http://localhost:5678")
API_KEY = os.environ.get("N8N_API_KEY")  # create one in n8n under Settings > n8n API


def check_n8n():
    # 1. Is the instance reachable? /healthz returns HTTP 200 when it is.
    try:
        up = requests.get(f"{N8N_HOST}/healthz", timeout=5).status_code == 200
    except requests.RequestException as error:
        print(f"n8n unreachable: {error}")
        sys.exit(1)
    print(f"n8n reachable: {up}")

    # 2. How many workflows are switched on? Needs an API key.
    if not API_KEY:
        print("Set N8N_API_KEY to also count active workflows.")
        return
    resp = requests.get(
        f"{N8N_HOST}/api/v1/workflows",
        params={"active": "true"},
        headers={"X-N8N-API-KEY": API_KEY},
        timeout=5,
    )
    resp.raise_for_status()
    print(f"Active workflows: {len(resp.json().get('data', []))}")


if __name__ == "__main__":
    check_n8n()
```

In plain words: it calls the `/healthz` address, which answers with the web status code 200 when the instance is reachable, and stops with an error if it is not. Then, with a key, it asks n8n's API for active workflows and prints how many there are. [n8n's monitoring guide](https://docs.n8n.io/hosting/logging-monitoring/monitoring/) notes that `/healthz` does not check the database, so pair it with a database check if you need one. Without n8n running, the script prints that it is unreachable and exits with an error code, which is exactly what an uptime monitor wants to see.

---

Full explanation: [n8n for beginners: run it yourself or use n8n Cloud?](https://analyticsmadesimple.com/tutorials/n8n-from-zero-self-hosted-vs-cloud/)
