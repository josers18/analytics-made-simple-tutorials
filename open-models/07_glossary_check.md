# How to spend your first hour with Z.ai, Zhipu's chat app for its GLM models

> Companion code for [How to spend your first hour with Z.ai, Zhipu's chat app for its GLM models](https://analyticsmadesimple.com/tutorials/first-hour-with-zai-chat-workspace-prompts/) on Analytics Made Simple.

## Files
- [`07_glossary_check.py`](./07_glossary_check.py)

## How to run

`python3 07_glossary_check.py`

## Minutes 45 to 60: how do you turn it into something your boss can use?

Then check the draft against your glossary. The short script below does it for a made-up glossary and a made-up translated paragraph. It needs only Python.

```python
# Check a translated draft against your approved glossary.
# The glossary and the draft are made up for practice.
glossary = {
    "低功耗蓝牙": "Bluetooth Low Energy",
    "温湿度传感器": "temperature and humidity sensor",
    "使用温度范围": "operating temperature range",
}

draft = (
    "This indoor climate sensor connects over Bluetooth Low Energy. "
    "Battery life drops in cold rooms, so print the working temperature "
    "range on the box."
)

for source, approved in glossary.items():
    status = "ok" if approved.lower() in draft.lower() else "MISSING"
    print(f"{status:8} {source} -> {approved}")
```

Running it prints:

Output shown in the post:

```text
ok       低功耗蓝牙 -> Bluetooth Low Energy
MISSING  温湿度传感器 -> temperature and humidity sensor
MISSING  使用温度范围 -> operating temperature range
```

---

Full explanation: [How to spend your first hour with Z.ai, Zhipu's chat app for its GLM models](https://analyticsmadesimple.com/tutorials/first-hour-with-zai-chat-workspace-prompts/)
