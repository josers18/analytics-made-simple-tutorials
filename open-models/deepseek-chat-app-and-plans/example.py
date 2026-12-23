# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What you get with DeepSeek's free chat app and its paid plans (https://analyticsmadesimple.com/tutorials/deepseek-chat-app-and-plans/)
# License: MIT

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
