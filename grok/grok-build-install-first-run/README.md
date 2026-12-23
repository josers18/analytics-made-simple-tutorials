# How to install Grok Build and get through your first run

> Companion code for [How to install Grok Build and get through your first run](https://analyticsmadesimple.com/tutorials/grok-build-install-first-run/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)
- [`commands_3.sh`](./commands_3.sh)
- [`commands_4.sh`](./commands_4.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Installing on each operating system

After the script finishes, open a **new** terminal tab so your `PATH` (the list of places your computer looks for commands) picks up the new program. Then check that the command exists:

```bash
which grok
grok --help
```

If `which grok` prints nothing, your shell is still using the old `PATH`. Quit Terminal or Windows Terminal completely, reopen it, and try again. If help text appears, you have the program installed, but you do not yet have a safe session.

## Your first grok in a practice folder

Here is an example:

```bash
mkdir -p ~/sandbox/warehouse-export-toy
cd ~/sandbox/warehouse-export-toy
git init
printf '%s\n' '# toy export' > README.md
git add README.md
git commit -m "start toy sandbox"
grok
```

That last line opens the TUI in this folder. If you already have a small internal sample project, clone that instead and skip the `printf` lines. The point is the `cd` command, because the agent inherits your current directory. Starting in `~` or `~/Desktop` is how yesterday's 2.1 gigabyte copy ends up in the agent's view.

## Signing in with a browser or an API key

Some machines have no browser, such as servers you reach over a remote login and automated build machines. The official docs say to export an API key (the secret code that links the tool to your account) and then start `grok`:

```bash
export XAI_API_KEY="xai-..."
grok
```

Create that key in [console.x.ai](https://console.x.ai). Chat subscription money and API credits are separate systems, so a SuperGrok login in the browser does not automatically pay for `XAI_API_KEY` usage. If you paste a real key into a screenshot, a public note, or a chat thread, rotate it right away. The placeholder in this post is `xai-...` on purpose.

If login works and the TUI is up, run inspect from a second terminal in the same folder, or use the inspect command the client exposes:

```bash
cd ~/sandbox/warehouse-export-toy
grok inspect
```

Inspect lists what Grok discovered: config sources, instruction files, skills, plugins, hooks, and extra tool servers. On a fresh toy project the list should look thin, and that is a good sign. If your first inspect already shows nine tool servers and a browser plugin, you started in someone else's fully loaded project, so back out. You wanted a practice folder, not a Christmas tree.

---

Full explanation: [How to install Grok Build and get through your first run](https://analyticsmadesimple.com/tutorials/grok-build-install-first-run/)
