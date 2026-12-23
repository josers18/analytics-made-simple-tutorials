// Analytics Made Simple (analyticsmadesimple.com)
// Tutorial: How to make workflow automations reliable with retries and human approvals (https://analyticsmadesimple.com/tutorials/production-reliability-workflow-automation-retries-idempotency-human-approvals/)
// License: MIT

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
