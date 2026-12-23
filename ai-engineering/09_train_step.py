# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to prepare a dataset for fine-tuning an AI model (https://analyticsmadesimple.com/tutorials/preparing-instruction-datasets-alpaca-sharegpt-formatting/)
# License: MIT

import torch
from trl import SFTTrainer, SFTConfig
from unsloth.chat_templates import train_on_responses_only

# model and tokenizer come from FastLanguageModel, ds from prepare_dataset.py
trainer = SFTTrainer(
    model=model,
    tokenizer=tokenizer,
    train_dataset=ds,
    args=SFTConfig(
        dataset_text_field="text",
        max_seq_length=2048,
        per_device_train_batch_size=2,
        gradient_accumulation_steps=4,
        warmup_steps=5,
        max_steps=60,
        learning_rate=2e-4,
        fp16=not torch.cuda.is_bf16_supported(),
        bf16=torch.cuda.is_bf16_supported(),
        logging_steps=1,
        output_dir="outputs",
    ),
)

# Grade only the answer: everything before "### Response:" gets label -100
trainer = train_on_responses_only(
    trainer,
    instruction_part="### Instruction:\n",
    response_part="### Response:\n",
)

trainer.train()
