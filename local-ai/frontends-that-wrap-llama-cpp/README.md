# How to add a ChatGPT-style chat window to llama.cpp with Open WebUI

> Companion code for [How to add a ChatGPT-style chat window to llama.cpp with Open WebUI](https://analyticsmadesimple.com/tutorials/frontends-that-wrap-llama-cpp/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)
- [`docker-compose.yml`](./docker-compose.yml)
- [`continue-config.yaml`](./continue-config.yaml): copy it to `~/.continue/config.yaml` if you use Continue.

## How to run

Save `docker-compose.yml` in an empty folder, start `llama-server` on port 8080, then run the Docker commands from that folder.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Running Open WebUI

To start it, run:

```bash
# Start Open WebUI in detached background mode
docker compose up -d

# Inspect container startup logs
docker compose logs -f open-webui
```

The first command starts Open WebUI in the background, using the settings in the compose file above. The second shows its startup messages as they arrive, so you can see when it is ready or why it stopped.

## The two settings files

```yaml
# docker-compose.yml for Open WebUI connected to local llama-server
services:
  open-webui:
    image: ghcr.io/open-webui/open-webui:main
    container_name: open-webui
    restart: unless-stopped
    ports:
      - "3000:8080"
    environment:
      # Point to host machine llama-server instance
      - OPENAI_API_BASE_URL=http://host.docker.internal:8080/v1
      - OPENAI_API_KEY=not-needed
      # Disable external telemetry and cloud phone-home
      - SCARF_NO_ANALYTICS=true
      - DO_NOT_TRACK=true
      # Keep web search off for strict offline use (it is off by default)
      - ENABLE_WEB_SEARCH=false
    extra_hosts:
      # Enable Linux containers to resolve host machine IP
      - "host.docker.internal:host-gateway"
    volumes:
      - open-webui-data:/app/backend/data

volumes:
  open-webui-data:
```

```yaml
# ~/.continue/config.yaml
name: Local assistant
version: 1.0.0
schema: v1
models:
  - name: Local Qwen3.5 9B
    provider: openai
    model: local-assistant
    apiBase: http://localhost:8080/v1
    roles:
      - chat
      - edit
      - autocomplete
```

---

Full explanation: [How to add a ChatGPT-style chat window to llama.cpp with Open WebUI](https://analyticsmadesimple.com/tutorials/frontends-that-wrap-llama-cpp/)
