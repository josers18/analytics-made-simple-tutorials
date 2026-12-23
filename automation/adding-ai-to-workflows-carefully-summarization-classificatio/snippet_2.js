// Analytics Made Simple (analyticsmadesimple.com)
// Tutorial: How to add AI to your automation workflows safely (https://analyticsmadesimple.com/tutorials/adding-ai-to-workflows-carefully-summarization-classification-guardrails/)
// License: MIT

// Validation and Gating Node in n8n
for (const item of $input.all()) {
  const triage = item.json.ai_output;
  const isHighConfidence = triage.confidence_score >= 0.85;
  const isCriticalUrgency = triage.urgency === "critical" || triage.sentiment === "hostile";

  // Business rule: Critical urgency or low confidence MUST route to human tier-two queue
  if (!isHighConfidence || isCriticalUrgency) {
    item.json.route = "human_escalation_queue";
    item.json.routingReason = !isHighConfidence
      ? `Low AI confidence (${triage.confidence_score})`
      : `High urgency ticket (${triage.urgency} / ${triage.sentiment})`;
  } else {
    item.json.route = "automated_draft_queue";
    item.json.routingReason = "High confidence routine inquiry";
  }
}
return $input.all();
