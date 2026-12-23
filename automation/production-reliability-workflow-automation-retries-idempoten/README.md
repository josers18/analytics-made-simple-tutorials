# How to make workflow automations reliable with retries and human approvals

> Companion code for [How to make workflow automations reliable with retries and human approvals](https://analyticsmadesimple.com/tutorials/production-reliability-workflow-automation-retries-idempotency-human-approvals/) on Analytics Made Simple.

## Files

- [`snippet_1.js`](./snippet_1.js)
- [`snippet_2.js`](./snippet_2.js)

## How to run

JavaScript snippets are written for the tool named in the post (for example an n8n Code step) and do not run on their own unless the post says so.

## Why instant retries make outages worse

Here it is in JavaScript, which you can use in an n8n Code step or your own script:

```javascript
// Resilient retry delay calculator with Full Jitter
function calculateBackoffDelay(attempt, baseSeconds = 2, maxSeconds = 300) {
  // Calculate exponential ceiling: 2^attempt * baseSeconds
  const exponentialCeiling = Math.min(maxSeconds, baseSeconds * Math.pow(2, attempt));

  // Apply full randomized jitter between 0 and ceiling
  const jitteredDelayMs = Math.floor(Math.random() * exponentialCeiling * 1000);
  return jitteredDelayMs;
}

// Attempt 0: 0 to 2 seconds
// Attempt 1: 0 to 4 seconds
// Attempt 2: 0 to 8 seconds
// Attempt 3: 0 to 16 seconds
// Attempt 4: 0 to 32 seconds
```

In plain words: the window doubles with each attempt, up to a cap of 300 seconds, and the function picks a random point inside it. Tested 2,000 times per attempt, every delay fell inside the windows in the comments, from 0 to 2 seconds on the first retry up to 0 to 32 seconds on the fifth. Because each of the two hundred workflows picks its own random wait, their retries spread out over time instead of arriving together.

## Making writes safe to repeat

This code does that with Redis, a fast in-memory data store. It uses the [SET command](https://redis.io/docs/latest/commands/set/) with two options: NX, which only sets the key if it does not exist yet, and EX, which deletes it after 86,400 seconds, one day:

```javascript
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
```

In plain words: it tries to store a key named after the event ID. If the key already exists, another run has handled or is handling that event, so this run reports a duplicate and the workflow should reply "OK" and stop. To use an outside package such as `redis` in an n8n Code step on your own server, n8n's documentation on [using modules in the Code node](https://docs.n8n.io/hosting/configuration/configuration-examples/modules-in-code-node/) explains the setting that allows it.

---

Full explanation: [How to make workflow automations reliable with retries and human approvals](https://analyticsmadesimple.com/tutorials/production-reliability-workflow-automation-retries-idempotency-human-approvals/)
