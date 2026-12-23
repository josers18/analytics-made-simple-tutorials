#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to keep an AI agent from touching your real files and passwords (https://analyticsmadesimple.com/tutorials/ai-privacy-defaults-sandboxes-permission-boundaries/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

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
