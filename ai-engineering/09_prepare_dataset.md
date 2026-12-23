# How to prepare a dataset for fine-tuning an AI model

> Companion code for [How to prepare a dataset for fine-tuning an AI model](https://analyticsmadesimple.com/tutorials/preparing-instruction-datasets-alpaca-sharegpt-formatting/) on Analytics Made Simple.

## Files
- [`09_prepare_dataset.py`](./09_prepare_dataset.py)
- [`09_train_step.py`](./09_train_step.py)

## How to run

`pip install datasets`, then `python3 09_prepare_dataset.py`. `09_train_step.py` is the training step to paste after it in a GPU session that already has `model` and `tokenizer`; it does not run on its own.

## Step-by-step code: building a production dataset pipeline

Save the following script as `prepare_dataset.py`.

```python
# prepare_dataset.py: format Alpaca-style records, drop bad ones, and add the stop marker
import json
from datasets import Dataset

EOS = "<|im_end|>"  # use your model's own end marker, e.g. tokenizer.eos_token

records = [  # made-up examples for practice
    {"instruction": "List each procedure and its date as JSON.",
     "input": "Gallbladder surgery on January 12, 2026, then an ultrasound on January 19, 2026.",
     "output": json.dumps([{"procedure": "gallbladder surgery", "date": "2026-01-12"},
                           {"procedure": "ultrasound", "date": "2026-01-19"}])},
    {"instruction": "Explain what a low-rank update is in one sentence.",
     "input": "",
     "output": "It is a change to a big grid of numbers that can be written as the product of two thin grids."},
    {"instruction": "Summarize this.", "input": "Too short.", "output": ""},  # bad: empty answer
]

TEMPLATE = ("Below is an instruction that describes a task{ctx}. "
            "Write a response that completes the request.\n\n"
            "### Instruction:\n{instruction}\n\n{input_block}### Response:\n{output}")


def to_text(r):
    has_input = bool(r["input"].strip())
    text = TEMPLATE.format(
        ctx=", paired with an input that provides context" if has_input else "",
        instruction=r["instruction"],
        input_block=f"### Input:\n{r['input']}\n\n" if has_input else "",
        output=r["output"],
    )
    return {"text": text + EOS}


ds = Dataset.from_list(records)
ds = ds.filter(lambda r: r["output"].strip() != "")           # drop empty answers
ds = ds.map(to_text)
ds = ds.filter(lambda r: 30 < len(r["text"]) < 8_000)          # drop too short or too long

print(f"Kept {len(ds)} of {len(records)} records")
print(ds[0]["text"])
```

It needs only `pip install datasets`. Running it prints.

Output shown in the post:

```text
Kept 2 of 3 records
Below is an instruction that describes a task, paired with an input that provides context. Write a response that completes the request.

### Instruction:
List each procedure and its date as JSON.

### Input:
Gallbladder surgery on January 12, 2026, then an ultrasound on January 19, 2026.

### Response:
[{"procedure": "gallbladder surgery", "date": "2026-01-12"}, {"procedure": "ultrasound", "date": "2026-01-19"}]<|im_end|>
```

## Integrating with Unsloth: response-only loss masking in action

Once your dataset is formatted, turning on response-only loss masking is quick. Unsloth’s `train_on_responses_only` wraps the trainer so only the answer counts. This part needs a graphics chip (GPU) and the model loaded with Unsloth.

```python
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
```

With this setup, each token in the instruction and input sections gets a label of `-100`. Your GPU spends all of its training effort learning to generate the response pattern itself. That speeds up convergence and stops the model from echoing the prompt back.

---

Full explanation: [How to prepare a dataset for fine-tuning an AI model](https://analyticsmadesimple.com/tutorials/preparing-instruction-datasets-alpaca-sharegpt-formatting/)
