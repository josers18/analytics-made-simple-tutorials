# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How do you save and share an AI model after fine-tuning it? (https://analyticsmadesimple.com/tutorials/exporting-and-deployment-gguf-ollama-vllm-hugging-face/)
# License: MIT

from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")
reply = client.completions.create(
    model="my-model",
    prompt="Below is an instruction that describes a task. Write a response that "
           "appropriately completes the request.\n\n### Instruction:\n"
           "Summarize: the meeting moved to Friday.\n\n### Response:\n",
    max_tokens=100,
)
print(reply.choices[0].text)
