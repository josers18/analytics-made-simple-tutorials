# How do you save and share an AI model after fine-tuning it?

> Companion code for [How do you save and share an AI model after fine-tuning it?](https://analyticsmadesimple.com/tutorials/exporting-and-deployment-gguf-ollama-vllm-hugging-face/) on Analytics Made Simple.

## Files
- [`05_export_model.py`](./05_export_model.py)
- [`05_Modelfile`](./05_Modelfile)
- [`05_run_with_ollama.sh`](./05_run_with_ollama.sh)
- [`05_serve_with_vllm.sh`](./05_serve_with_vllm.sh)
- [`05_ask_server.py`](./05_ask_server.py)

## How to run

Needs a GPU machine with Unsloth and a saved `llama_lora` adapter from your own training run. Edit the `.gguf` name in the Modelfile first (`ollama create my-model -f 05_Modelfile`).

## The export script

This script loads the adapter saved at the end of the previous post and writes all three versions. It needs an Nvidia GPU, such as the free Colab session used there.

```python
# export_model.py: save a fine-tuned Unsloth model three ways
from unsloth import FastLanguageModel

# Load the adapter saved at the end of the previous post's training run
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="llama_lora",
    max_seq_length=2048,
    load_in_4bit=True,
)

# 1. The small adapter on its own (needs the base model at run time)
model.save_pretrained("export/lora_adapter")
tokenizer.save_pretrained("export/lora_adapter")

# 2. Adapter merged into the base model, saved as 16-bit Safetensors (for vLLM)
model.save_pretrained_merged("export/merged_16bit", tokenizer, save_method="merged_16bit")

# 3. A compressed GGUF file (for Ollama and llama.cpp)
model.save_pretrained_gguf("export/gguf", tokenizer, quantization_method="q4_k_m")

# Optional: publish the merged model to the Hugging Face Hub
# model.push_to_hub_merged("your-username/your-model", tokenizer,
#                          save_method="merged_16bit", token="YOUR_HF_TOKEN")
```

In plain words, the script saves the adapter alone, then a merged 16-bit copy for servers, then a 4-bit GGUF file for laptops. The commented lines at the end upload the merged model to the Hugging Face Hub if you add your own repository name (the project folder on the Hub) and an access token (a password for your code).

## Run it locally with Ollama

Create a file named `Modelfile` next to your GGUF file. The prompt layout and stop marker must match training, otherwise the model may ramble or ignore instructions. The [Ollama Modelfile reference](https://docs.ollama.com/modelfile) lists every option.

```text
# Modelfile
FROM ./export/gguf/your-model.Q4_K_M.gguf   # use the exact .gguf name Unsloth wrote

PARAMETER temperature 0.2
PARAMETER stop "<|end_of_text|>"

# Use the same prompt layout the model was trained on (Alpaca, in this series)
TEMPLATE """Below is an instruction that describes a task. Write a response that appropriately completes the request.

### Instruction:
{{ .Prompt }}

### Response:
"""
```

Then build and try it from a terminal, the text window where you type commands:

```bash
ollama create my-model -f Modelfile
ollama run my-model "Summarize this paragraph in one sentence: ..."
```

The first command builds a local model called my-model from the settings in your Modelfile, and the second runs it with a test request. If the answer comes back in the format you set, the model and its template are working.

## Serve it with vLLM

For many users at once, serve the merged model with [vLLM](https://docs.vllm.ai/en/latest/cli/serve/), which offers an API in the same style as OpenAI’s:

```bash
pip install vllm
vllm serve ./export/merged_16bit \
  --served-model-name my-model \
  --port 8000 \
  --max-model-len 4096
```

Other programs can then call it with the standard OpenAI Python client. Because this series trained in the Alpaca layout, the example sends a plain prompt in that layout:

```python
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
```

Running a model to get answers is called inference. Hugging Face’s own software for it, Text Generation Inference, is now in [maintenance mode](https://huggingface.co/docs/text-generation-inference/index), so new projects usually start with vLLM.

---

Full explanation: [How do you save and share an AI model after fine-tuning it?](https://analyticsmadesimple.com/tutorials/exporting-and-deployment-gguf-ollama-vllm-hugging-face/)
