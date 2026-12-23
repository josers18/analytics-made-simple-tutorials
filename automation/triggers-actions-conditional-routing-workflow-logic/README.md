# How workflow automation works: triggers, actions, and conditions

> Companion code for [How workflow automation works: triggers, actions, and conditions](https://analyticsmadesimple.com/tutorials/triggers-actions-conditional-routing-workflow-logic/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Hands-on code: writing a resilient conditional routing node in Python

Here is that same decision logic written out in Python instead of dragged onto a screen. The function below takes in a return request, also called an RMA (return merchandise authorization), checks it against a few business rules, and sends it down the right path. Figure 3 shows the three rules.

```python
from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class ReturnRequest:
    rma_id: str
    order_id: str
    item_value: float
    reason: str
    customer_tier: str
    prior_returns_count: int

def evaluate_and_route_rma(rma: ReturnRequest) -> Dict[str, Any]:
    # Rule 1: Fraud and High-Risk Flagging
    if rma.item_value > 500.0 or rma.prior_returns_count >= 3:
        return {
            "action": "ROUTE_TO_FRAUD_QUEUE",
            "reason": "High item value or frequent return history",
            "priority": "HIGH",
            "requires_human_signoff": True,
            "shipping_label_type": None
        }

    # Rule 2: Low-Value Economic Friction Elimination
    if rma.item_value < 20.0 and rma.customer_tier in ["VIP", "LOYAL"]:
        return {
            "action": "INSTANT_REFUND_NO_RETURN",
            "reason": "Item cost lower than return shipping fee",
            "priority": "LOW",
            "requires_human_signoff": False,
            "shipping_label_type": None
        }

    # Rule 3: Standard Return with Carrier Ground Label
    return {
        "action": "GENERATE_STANDARD_RETURN_LABEL",
        "reason": "Standard compliant return claim",
        "priority": "NORMAL",
        "requires_human_signoff": False,
        "shipping_label_type": "USPS_GROUND_ADVANTAGE"
    }

# Example execution with varied customer payloads
sample_return = ReturnRequest(
    rma_id="RMA-9042",
    order_id="ORD-88219",
    item_value=14.50,
    reason="Wrong color received",
    customer_tier="VIP",
    prior_returns_count=0
)

result = evaluate_and_route_rma(sample_return)
print(f"RMA Routing Decision: {result['action']} (Reason: {result['reason']})")
```

Running it prints `RMA Routing Decision: INSTANT_REFUND_NO_RETURN (Reason: Item cost lower than return shipping fee)`, because the $14.50 item from a VIP customer matches rule 2.

---

Full explanation: [How workflow automation works: triggers, actions, and conditions](https://analyticsmadesimple.com/tutorials/triggers-actions-conditional-routing-workflow-logic/)
