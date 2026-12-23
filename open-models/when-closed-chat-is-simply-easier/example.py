# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: When ChatGPT or Claude is easier than running your own AI model (https://analyticsmadesimple.com/tutorials/when-closed-chat-is-simply-easier/)
# License: MIT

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
