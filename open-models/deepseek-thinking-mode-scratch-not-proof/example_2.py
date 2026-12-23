# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: DeepSeek thinking mode: why its step-by-step reasoning is not proof (https://analyticsmadesimple.com/tutorials/deepseek-thinking-mode-scratch-not-proof/)
# License: MIT

from openai import OpenAI

client = OpenAI(
    api_key="YOUR_DEEPSEEK_API_KEY",
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {
            "role": "user",
            "content": (
                "Contribution margin from billed 412800 and cogs 397526. "
                "Returns total 14280. Recovered cogs 7376. "
                "Do not treat this reply as an audit."
            ),
        }
    ],
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

scratch = response.choices[0].message.reasoning_content or ""
final = response.choices[0].message.content or ""
print("scratch_words", len(scratch.split()))
print("final", final)
