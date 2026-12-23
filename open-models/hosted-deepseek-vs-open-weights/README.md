# Is DeepSeek private? Its website vs running its open models yourself

> Companion code for [Is DeepSeek private? Its website vs running its open models yourself](https://analyticsmadesimple.com/tutorials/hosted-deepseek-vs-open-weights/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Pick the way before the next paste

Here is the same rule as a small script, so you can see the logic written down. The failing case is your Monday morning. Run it in your head before the next CSV.

```python
badges = 3104
site_tab_logged_in = True
ollama_pull_done = True
hf_checkpoint_on_disk = False
runner_loaded = False
job = "private_ids"  # public_faq | private_ids | production_volume | offline

def prompt_destination(job, site_tab, runner_ok, files_ok):
    if job == "private_ids" and not runner_ok:
        return "STOP: IDs cannot go to chat.deepseek.com or api.deepseek.com"
    if job == "public_faq":
        return "website OK if policy allows; skip the Files tab"
    if job == "production_volume":
        return "API meter with a spend cap; still a DeepSeek host"
    if job == "offline" and not (files_ok and runner_ok):
        return "STOP: airplane mode will fail until files plus runner exist"
    if site_tab and not runner_ok:
        return "website: Hangzhou lab hosts, not your laptop"
    return "name the door on a sticky, then toy paste three rows"

print("pull_done", ollama_pull_done, "badges", badges)
print(prompt_destination(job, site_tab_logged_in, runner_loaded, hf_checkpoint_on_disk))
```

What that code prints:

Output shown in the post:

```text
pull_done True badges 3104
STOP: IDs cannot go to chat.deepseek.com or api.deepseek.com
```

---

Full explanation: [Is DeepSeek private? Its website vs running its open models yourself](https://analyticsmadesimple.com/tutorials/hosted-deepseek-vs-open-weights/)
