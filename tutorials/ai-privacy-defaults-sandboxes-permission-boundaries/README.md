# How to keep an AI agent from touching your real files and passwords

> Companion code for [How to keep an AI agent from touching your real files and passwords](https://analyticsmadesimple.com/tutorials/ai-privacy-defaults-sandboxes-permission-boundaries/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)
- [`commands_3.sh`](./commands_3.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## 1. Git worktrees: the zero-overhead code sandbox

If all you need an agent to do is rewrite code, write documentation, or add tests, you don't need a full container. A git worktree does the job: it checks out your repository (a project folder that keeps every version of its files) into a separate folder on its own branch, so it can't touch your main branch by accident.

```bash
# Create an isolated sandbox branch and worktree directory:
$ git worktree add ../agent-sandbox-refactor -b agent/payment-refactor

# Point your agent strictly to the isolated worktree:
$ cd ../agent-sandbox-refactor && claude

# Review the clean diff before merging back to main:
$ git diff main..agent/payment-refactor
```

If the agent breaks something, edits the wrong file, or makes a mess of the syntax, your real working branch is never touched. You just delete the worktree folder and the branch, and it's gone. Keep in mind a worktree only isolates code changes. It does nothing to stop the agent from reaching the internet or reading files elsewhere on your computer.

## Keeping the agent from calling home, and hiding secrets automatically

Here's how to set up a lightweight network that blocks all outbound internet traffic and only allows the agent to reach your internal test database:

```bash
# Create an isolated internal network without internet gateway:
$ docker network create --internal isolated-agent-net

# Launch the agent container attached strictly to the internal network:
$ docker run --rm -it \
    --network isolated-agent-net \
    --read-only \
    --tmpfs /tmp \
    --user 1000:1000 \
    -v $(pwd)/app:/workspace:rw \
    fintech-agent-runner:latest
```

If the agent tries to reach an address out on the open internet, the operating system blocks it instantly. If the agent truly needs a package, route the download through an internal mirror, such as Artifactory. It should only offer packages your team has approved.

## Worked example: locking down a payment reconciliation agent

After a scare like the one at the start of this post, a tighter setup looks like this. To have an agent such as Claude Code work on payment reconciliation, you run a small wrapper script, here called `safe-agent`, instead of starting the tool directly:

```bash
#!/usr/bin/env bash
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
```

Inside this setup, the agent can write code, run its tests against fake local databases, catch its own errors, and try again as many times as it needs. Because real production secrets are never given to the container in the first place, and the system files are locked down, there's nothing sensitive left for a leak to expose.

---

Full explanation: [How to keep an AI agent from touching your real files and passwords](https://analyticsmadesimple.com/tutorials/ai-privacy-defaults-sandboxes-permission-boundaries/)
