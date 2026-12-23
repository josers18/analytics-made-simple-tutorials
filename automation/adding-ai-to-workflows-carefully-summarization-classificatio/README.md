# How to add AI to your automation workflows safely

> Companion code for [How to add AI to your automation workflows safely](https://analyticsmadesimple.com/tutorials/adding-ai-to-workflows-carefully-summarization-classification-guardrails/) on Analytics Made Simple.

## Files

- [`snippet_1.js`](./snippet_1.js)
- [`snippet_2.js`](./snippet_2.js)

## How to run

JavaScript snippets are written for the tool named in the post (for example an n8n Code step) and do not run on their own unless the post says so.

## A support ticket workflow built this way

First, a Code node cleans each incoming email, which arrives through a webhook, a message the help desk sends to n8n when a ticket comes in:

```javascript
// Preprocessing node in n8n: Sanitize untrusted input
for (const item of $input.all()) {
  const rawBody = item.json.body || item.json.text || "";

  // 1. Remove HTML markup and script tags
  let cleanText = rawBody.replace(/<[^>]*>?/gm, " ").trim();

  // 2. Remove standard email reply headers and signatures
  cleanText = cleanText.split(/On .* wrote:/i)[0];
  cleanText = cleanText.split(/-----Original Message-----/i)[0];
  cleanText = cleanText.split(/Sent from my iPhone/i)[0];

  // 3. Truncate extreme length to protect token consumption (max 600 words)
  const words = cleanText.split(/\s+/);
  if (words.length > 600) {
    cleanText = words.slice(0, 600).join(" ") + "... [Content Truncated for AI Analysis]";
  }

  item.json.sanitizedText = cleanText;
  item.json.customerEmail = item.json.from || "unknown@customer.com";
  item.json.ticketId = item.json.id || `TICK-${Date.now()}`;
}
return $input.all();
```

In plain words: it removes HTML tags, cuts the email off where the quoted earlier thread begins, and limits it to 600 words. Tested with a sample message containing bold tags and a quoted reply, it returned only "Hi, I was charged twice for order 1182."

Then a second Code node checks the answer before anything happens:

```javascript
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
```

In plain words: anything with a confidence score under 0.85, or rated critical, or from a hostile customer, goes to a person. Everything else goes to the draft queue. Tested with three sample answers, it sent a 0.92 routine ticket to the draft queue, a 0.6 ticket to a person because of low confidence, and a critical ticket to a person even at 0.95.

---

Full explanation: [How to add AI to your automation workflows safely](https://analyticsmadesimple.com/tutorials/adding-ai-to-workflows-carefully-summarization-classification-guardrails/)
