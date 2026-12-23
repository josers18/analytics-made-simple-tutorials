# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How do you save and share an AI model after fine-tuning it? (https://analyticsmadesimple.com/tutorials/exporting-and-deployment-gguf-ollama-vllm-hugging-face/)
# License: MIT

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
