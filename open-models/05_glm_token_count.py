# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Which GLM model should you use? Zhipu AI's model tiers explained (https://analyticsmadesimple.com/tutorials/glm-capabilities-map/)
# License: MIT

from transformers import AutoTokenizer
import tiktoken
zh = "本产品为室内温湿度传感器，采用低功耗蓝牙连接。电池在零下十度环境中续航明显缩短，请在包装和说明书中注明使用温度范围。"
en = "This product is an indoor temperature and humidity sensor that connects over Bluetooth Low Energy. Battery life drops noticeably at minus ten degrees Celsius, so state the operating temperature range on the packaging and in the manual."
glm = AutoTokenizer.from_pretrained("zai-org/GLM-5.2")
gpt = tiktoken.get_encoding("o200k_base")
old = tiktoken.get_encoding("cl100k_base")
for name, count in [("GLM-5.2", lambda t: len(glm.encode(t, add_special_tokens=False))),
                    ("o200k_base", lambda t: len(gpt.encode(t))),
                    ("cl100k_base", lambda t: len(old.encode(t)))]:
    print(f"{name:12} chinese={count(zh):3}  english={count(en):3}")
print("chinese characters:", len(zh))
