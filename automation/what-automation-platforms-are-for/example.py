# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What Is an Automation Platform? The Glue Between Modern Apps (https://analyticsmadesimple.com/tutorials/what-automation-platforms-are-for/)
# License: MIT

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
