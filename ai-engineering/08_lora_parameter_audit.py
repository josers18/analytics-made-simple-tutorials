# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What are LoRA and QLoRA, and how do they make fine-tuning cheaper? (https://analyticsmadesimple.com/tutorials/lora-and-qlora-demystified-rank-alpha-quantization/)
# License: MIT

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
