// Analytics Made Simple (analyticsmadesimple.com)
// Tutorial: How to add AI to your automation workflows safely (https://analyticsmadesimple.com/tutorials/adding-ai-to-workflows-carefully-summarization-classification-guardrails/)
// License: MIT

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
