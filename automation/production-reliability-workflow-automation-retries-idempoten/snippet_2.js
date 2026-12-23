// Analytics Made Simple (analyticsmadesimple.com)
// Tutorial: How to make workflow automations reliable with retries and human approvals (https://analyticsmadesimple.com/tutorials/production-reliability-workflow-automation-retries-idempotency-human-approvals/)
// License: MIT

// Inbound Webhook Idempotency Check in n8n Code Node
const redis = require("redis");
const client = redis.createClient({ url: process.env.REDIS_URL });

async function enforceIdempotency(eventId) {
  await client.connect();
  const lockKey = `idempotency:webhook:${eventId}`;

  // Atomic SET with NX (only if not exists) and EX (expire in 86400s / 24 hours)
  const acquired = await client.set(lockKey, "processing", { NX: true, EX: 86400 });

  if (!acquired) {
    // Key already exists! This is a duplicate delivery.
    console.log(`Duplicate event detected: ${eventId}. Skipping downstream execution.`);
    await client.disconnect();
    return { isDuplicate: true, status: "SKIPPED_DUPLICATE" };
  }

  await client.disconnect();
  return { isDuplicate: false, status: "ACQUIRED_LOCK" };
}
