# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: n8n for beginners: run it yourself or use n8n Cloud? (https://analyticsmadesimple.com/tutorials/n8n-from-zero-self-hosted-vs-cloud/)
# License: MIT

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
