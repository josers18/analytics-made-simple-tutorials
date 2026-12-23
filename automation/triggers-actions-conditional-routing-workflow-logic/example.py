# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How workflow automation works: triggers, actions, and conditions (https://analyticsmadesimple.com/tutorials/triggers-actions-conditional-routing-workflow-logic/)
# License: MIT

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
