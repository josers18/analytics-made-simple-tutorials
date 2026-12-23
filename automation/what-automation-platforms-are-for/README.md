# What Is an Automation Platform? The Glue Between Modern Apps

> Companion code for [What Is an Automation Platform? The Glue Between Modern Apps](https://analyticsmadesimple.com/tutorials/what-automation-platforms-are-for/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs the `flask` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Hands-on code: what a safe webhook receiver needs

Install Flask with `pip install flask`, and set `WEBHOOK_SECRET` to the shared secret you entered in the sending app's webhook settings.

```python
import hashlib
import hmac
import os
import time

from flask import Flask, jsonify, request

app = Flask(__name__)
# The shared secret you set in the sending app's webhook settings
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "change-me").encode()
PROCESSED_EVENTS = set()  # in production, store this in a database


@app.route("/webhooks/order-created", methods=["POST"])
def handle_order_created():
    # 1. Check the signature, so a stranger cannot send fake orders
    signature = request.headers.get("X-Hub-Signature-256", "")
    expected = "sha256=" + hmac.new(WEBHOOK_SECRET, request.data, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, expected):
        return jsonify({"error": "invalid signature"}), 403

    payload = request.get_json(silent=True)
    if not payload or "id" not in payload:
        return jsonify({"error": "malformed body"}), 400

    # 2. Ignore repeats, so a retried delivery is not processed twice
    event_id = payload["id"]
    if event_id in PROCESSED_EVENTS:
        return jsonify({"status": "ignored", "reason": "duplicate"}), 200
    PROCESSED_EVENTS.add(event_id)

    # 3. Keep only the fields the next app needs
    order = {
        "source_id": event_id,
        "customer": payload.get("customer", {}).get("email"),
        "total_amount": float(payload.get("current_total_price", 0.0)),
        "received_at": int(time.time()),
    }
    print(f"Accepted order {order['source_id']} for {order['customer']}")
    return jsonify({"status": "received", "event_id": event_id}), 200


if __name__ == "__main__":
    app.run(port=8080)
```

In plain words: the sending app signs each message with the shared secret, and the receiver recomputes that signature and rejects any message where it does not match, so strangers cannot send fake orders. Then it skips any event ID it has already handled, so a retried delivery is not processed twice. Last, it keeps only the fields the next app needs.

---

Full explanation: [What Is an Automation Platform? The Glue Between Modern Apps](https://analyticsmadesimple.com/tutorials/what-automation-platforms-are-for/)
