# Which GLM model should you use? Zhipu AI's model tiers explained

> Companion code for [Which GLM model should you use? Zhipu AI's model tiers explained](https://analyticsmadesimple.com/tutorials/glm-capabilities-map/) on Analytics Made Simple.

## Files
- [`05_glm_monthly_cost.py`](./05_glm_monthly_cost.py)
- [`05_glm_token_count.py`](./05_glm_token_count.py)

## How to run

`python3 05_glm_monthly_cost.py`. For the token count: `pip install transformers tiktoken`, then `python3 05_glm_token_count.py`.

## How much does the tier choice change your bill?

A lot, because the price gap between tiers is large. The short script below prices one made-up monthly workload, 40 million tokens in and 4 million out, on three tiers using the list prices above. It needs only Python.

```python
# Monthly cost of one workload on three GLM tiers.
# Prices are Z.ai's list prices in USD per million tokens, checked October 3, 2026.
PRICES = {
    "glm-5.3":        {"input": 1.40, "output": 4.40},
    "glm-5.3-flashx": {"input": 0.37, "output": 1.25},
    "glm-5.3-flash":  {"input": 0.15, "output": 0.50},
}

# A made-up workload: 40 million tokens in and 4 million out each month
tokens_in, tokens_out = 40_000_000, 4_000_000

for model, p in PRICES.items():
    cost = tokens_in / 1e6 * p["input"] + tokens_out / 1e6 * p["output"]
    print(f"{model:15} ${cost:8.2f} a month")
```

Running it prints:

Output shown in the post:

```text
glm-5.3         $   73.60 a month
glm-5.3-flashx  $   19.80 a month
glm-5.3-flash   $    8.00 a month
```

## Does GLM really use fewer tokens for Chinese text?

Somewhat fewer, but not by the huge margins you may read. We measured it on October 3, 2026, by counting tokens for one Chinese product notice and its English translation with three tokenizers. A tokenizer is the part of a model that splits text into tokens.

```python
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
```

Running it printed:

Output shown in the post:

```text
GLM-5.2      chinese= 35  english= 40
o200k_base   chinese= 47  english= 40
cl100k_base  chinese= 74  english= 40
chinese characters: 58
```

---

Full explanation: [Which GLM model should you use? Zhipu AI's model tiers explained](https://analyticsmadesimple.com/tutorials/glm-capabilities-map/)
