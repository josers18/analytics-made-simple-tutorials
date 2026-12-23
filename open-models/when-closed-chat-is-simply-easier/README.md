# When ChatGPT or Claude is easier than running your own AI model

> Companion code for [When ChatGPT or Claude is easier than running your own AI model](https://analyticsmadesimple.com/tutorials/when-closed-chat-is-simply-easier/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A two-minute checklist

The code below asks five yes-or-no questions and prints which kind of tool fits. Change the flags to match the job in front of you. It is a toy that runs on your own machine and does not call any API, so run it, read the printout, and then go to the door it names. Do not add a sixth flag called "but open feels cooler."

```python
# Two-minute door check. Toy flags only.
# As of writing (August 2026): Plus / Claude Pro ~$20; SuperGrok often ~$30.
answers = {
    "text_must_not_leave": False,  # unredacted files, HR, customer dumps
    "need_offline": False,  # plane, lab, no network
    "learning_the_stack": False,  # the lesson is Ollama / llama.cpp
    "huge_batch": False,  # volume that $20 caps or API $ will feel
    "need_app_tools": True,  # files, browse, memory, a phone app
}

def door(a):
    if a["text_must_not_leave"] or a["need_offline"]:
        return "LOCAL: stay offline. Confirm ollama list has no cloud id."
    if a["learning_the_stack"]:
        return "LOCAL for the lesson. Keep a closed chat for the thank-you."
    if a["huge_batch"]:
        return "LOCAL or a hosted open API. Do the token math this week."
    if a["need_app_tools"]:
        return "CLOSED CHAT: Plus/Pro (confirm price this week)."
    return "CLOSED CHAT. Do not spend three evenings matching a thank-you."

print(door(answers))
```

Here is what that code prints for the thank-you note, and for a later spreadsheet that cannot leave:

---

Full explanation: [When ChatGPT or Claude is easier than running your own AI model](https://analyticsmadesimple.com/tutorials/when-closed-chat-is-simply-easier/)
