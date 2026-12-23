# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to spend your first hour with Z.ai, Zhipu's chat app for its GLM models (https://analyticsmadesimple.com/tutorials/first-hour-with-zai-chat-workspace-prompts/)
# License: MIT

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
