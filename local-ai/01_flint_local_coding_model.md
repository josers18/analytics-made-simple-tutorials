# What is Flint? A free AI coding model you can run on your own computer

> Companion code for [What is Flint? A free AI coding model you can run on your own computer](https://analyticsmadesimple.com/tutorials/what-is-flint-recursive-free-coding-model-run-locally/) on Analytics Made Simple.

## Files
- [`01_flint_start.sh`](./01_flint_start.sh)
- [`01_flint_test_request.sh`](./01_flint_test_request.sh)

## How to run

Install [Ollama](https://ollama.com), run `bash 01_flint_start.sh`, then in a second terminal `bash 01_flint_test_request.sh`. The `rec` route shown below is an alternative; read its installer before you run it.

## On your own computer with Ollama

Ollama is a free app that downloads and runs open models on your computer with one command. It is the easiest local route if you are new to this. After [installing Ollama](https://ollama.com/download), open a terminal and run the command below. It downloads the 23 GB model the first time, so start it on a fast connection.

```bash
# Download Flint (about 23 GB the first time) and start a chat
ollama run flint:40b-a2b-qat-int4
```

When the chat prompt appears, ask it something small to confirm it works, then type `/bye` to leave. LM Studio, a desktop app with a point-and-click interface, also lists Flint; search for `recursivesi/flint` in its model library and pick a version that fits your memory.

## On a recent Mac with rec

Recursive also ships its own engine, called rec, tuned for M4 Pro, M5 Pro and M5 Max Macs. The [rec page](https://github.com/recursive-oss/rec) (checked October 22, 2026) reports 1.4 to 2.6 times the speed of llama.cpp, the most common open-source engine, on an M4 Pro with 48 GB. It installs with one line, and then `rec launch pi` starts the model and opens the Pi coding assistant already connected to it.

```bash
# Install rec (Apple Silicon M4 Pro, M5 Pro or M5 Max, 48 GB memory or more)
curl -fsSL https://raw.githubusercontent.com/recursive-oss/rec/main/install.sh | bash

# Check your Mac meets the requirements before the download
rec doctor

# Start Flint and open the Pi coding assistant, connected to it
rec launch pi

# Stop the model server when you are done, to free the memory
rec stop
```

The install line downloads and runs a script from the internet, so read it first if your company has rules about that. The `rec doctor` command checks that your Mac meets the requirements before it downloads 23 GB you cannot use.

## How to connect Flint to your own coding assistant

Before you point a coding assistant at it, check that the server answers. With Ollama running, this request asks Flint for a one-line reply. The address `127.0.0.1` means "this computer", so nothing leaves your machine.

```bash
curl http://127.0.0.1:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "flint:40b-a2b-qat-int4",
       "messages": [{"role": "user", "content": "Reply with one short sentence."}],
       "max_tokens": 4096}'
```

If you get back a reply inside a field called `choices`, the server works. If the request fails, open the Ollama app first, because the server only runs while Ollama is open.

---

Full explanation: [What is Flint? A free AI coding model you can run on your own computer](https://analyticsmadesimple.com/tutorials/what-is-flint-recursive-free-coding-model-run-locally/)
