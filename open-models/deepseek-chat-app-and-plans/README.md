# What you get with DeepSeek's free chat app and its paid plans

> Companion code for [What you get with DeepSeek's free chat app and its paid plans](https://analyticsmadesimple.com/tutorials/deepseek-chat-app-and-plans/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## What to check before paying for an unverified upgrade

Here is that same checklist written as a small script you can read out loud. Treat it as a named checkpoint, not a tool you actually need to run in production.

```python
from dataclasses import dataclass

@dataclass
class Door:
    url: str
    publisher: str
    mode: str  # Instant or Expert on the official tab
    would_email_this_file: bool

OFFICIAL = Door(
    url="https://chat.deepseek.com",
    publisher="Hangzhou DeepSeek Artificial Intelligence Co., Ltd",
    mode="Expert",  # Instant = V4-Flash, Expert = V4-Pro as of writing
    would_email_this_file=False,  # unreleased board numbers stay off the tab
)

def named_door(door: Door) -> list[str]:
    fails = []
    if door.url != "https://chat.deepseek.com":
        fails.append("URL is not the official chat host. Type it.")
    if "Hangzhou DeepSeek" not in door.publisher:
        fails.append("Publisher is not the Hangzhou lab. Do not install.")
    if door.mode not in {"Instant", "Expert"}:
        fails.append("Mode label is unknown. Confirm Instant or Expert live.")
    if not door.would_email_this_file:
        fails.append("You would not email this file. Do not paste it.")
    return fails or ["Door named. Paste only public copy."]

if __name__ == "__main__":
    for line in named_door(OFFICIAL):
        print(line)
```

Run against that late-night session, the script prints the paste warning even though the official URL had already been typed correctly. That paste warning is really the useful output here. `board_pack_14.pptx` had unreleased funnel stalls in it. Expert would have been the right mode for a public outline of the same idea. It would still have been the wrong choice for the actual sheet itself. The $19 checkout fails the URL and publisher checks well before you ever even reach the file question.

---

Full explanation: [What you get with DeepSeek's free chat app and its paid plans](https://analyticsmadesimple.com/tutorials/deepseek-chat-app-and-plans/)
