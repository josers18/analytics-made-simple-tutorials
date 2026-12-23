# What are LoRA and QLoRA, and how do they make fine-tuning cheaper?

> Companion code for [What are LoRA and QLoRA, and how do they make fine-tuning cheaper?](https://analyticsmadesimple.com/tutorials/lora-and-qlora-demystified-rank-alpha-quantization/) on Analytics Made Simple.

## Files
- [`08_lora_parameter_audit.py`](./08_lora_parameter_audit.py)

## How to run

Needs an NVIDIA GPU with `unsloth` installed: `python3 08_lora_parameter_audit.py`.

## Checking adapter parameters in Python

To see exactly how many parameters actually end up trainable, here's a short Python script using Unsloth. It counts trainable versus frozen parameters across the whole model.

```python
# lora_parameter_audit.py
import torch
from unsloth import FastLanguageModel

# Step 1: Load 4-bit Base Model
model_name = "unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit"
print(f"Loading {model_name}...")

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name=model_name,
    max_seq_length=2048,
    load_in_4bit=True
)

# Step 2: Configure LoRA with Recommended Hyperparameters
print("Injecting LoRA Adapters (r=16, alpha=16, all linear modules)...")
model = FastLanguageModel.get_peft_model(
    model,
    r=16,
    target_modules=[
        "q_proj", "k_proj", "v_proj", "o_proj",
        "gate_proj", "up_proj", "down_proj"
    ],
    lora_alpha=16,
    lora_dropout=0,
    bias="none",
    random_state=3407
)

# Step 3: Compute Exact Trainable Parameters
trainable_params = 0
all_params = 0

for name, param in model.named_parameters():
    all_params += param.numel()
    if param.requires_grad:
        trainable_params += param.numel()

percentage = 100 * (trainable_params / all_params)
print("--- LoRA Parameter Architecture Audit ---")
print(f"Total Base Model Parameters: {all_params:,}")
print(f"Trainable Adapter Parameters: {trainable_params:,}")
print(f"Trainable Parameter Ratio:   {percentage:.4f}%")
print(f"Base Parameters Frozen:      {100 - percentage:.4f}%")

# Step 4: Verify First Adapted Layer Matrix Dimensions
print("Inspecting First Self-Attention Adapted Layer:")
for name, module in model.named_modules():
    if "q_proj.lora_A" in name:
        print(f" -> LoRA Matrix A (q_proj): {name} | Shape: {module.default.weight.shape}")
    if "q_proj.lora_B" in name:
        print(f" -> LoRA Matrix B (q_proj): {name} | Shape: {module.default.weight.shape}")
        break

print("Done. Compare the trainable count with 41,943,040 for rank 16.")
```

This script needs an Nvidia GPU (a graphics chip, the kind of processor AI training runs on), such as a free Colab notebook. Run it, and you can see the real numbers behind this whole approach. With rank 16 on all seven linear layer types of an 8B Llama 3.1 model, the adapter has 41,943,040 trainable parameters, about half a percent of the model. Saved at 16-bit precision, that is a file of roughly 84 megabytes. That's light enough to check into version control, hand to a teammate, or merge straight back into the base model when you deploy it.

---

Full explanation: [What are LoRA and QLoRA, and how do they make fine-tuning cheaper?](https://analyticsmadesimple.com/tutorials/lora-and-qlora-demystified-rank-alpha-quantization/)
