#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to keep an AI agent from touching your real files and passwords (https://analyticsmadesimple.com/tutorials/ai-privacy-defaults-sandboxes-permission-boundaries/)
# License: MIT

# safe-agent: Hardened developer harness wrapper
set -euo pipefail

TASK_NAME="${1:-refactor-task}"
BRANCH="agent/${TASK_NAME}-$(date +%s)"
WORKTREE_DIR="../sandbox-${TASK_NAME}"

echo "[1/4] Creating isolated git worktree on branch ${BRANCH}..."
git worktree add "${WORKTREE_DIR}" -b "${BRANCH}"

echo "[2/4] Generating sanitized test environment..."
# Inject mock Stripe keys and synthetic local database credentials:
echo "ENVIRONMENT=sandbox_test" > "${WORKTREE_DIR}/.env"
echo "STRIPE_SECRET_KEY=sk_test_mock_51Nz84928174019284019" >> "${WORKTREE_DIR}/.env"
echo "DATABASE_URL=postgresql://test_user:test_pass@localhost:5433/test_reconciliation" >> "${WORKTREE_DIR}/.env"
echo "ALLOW_EXTERNAL_EGRESS=false" >> "${WORKTREE_DIR}/.env"

echo "[3/4] Launching sandboxed execution container..."
docker run --rm -it \
  --name "agent-${TASK_NAME}" \
  --read-only \
  --tmpfs /tmp:rw,noexec,nosuid,size=256m \
  --user 1000:1000 \
  -v "${WORKTREE_DIR}:/workspace:rw" \
  -w /workspace \
  fintech-agent-runner:latest

echo "[4/4] Execution complete. Generating security diff audit..."
git -C "${WORKTREE_DIR}" diff --stat main
echo "Review the changes above. To merge: git merge ${BRANCH}"
