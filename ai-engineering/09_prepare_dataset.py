# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to prepare a dataset for fine-tuning an AI model (https://analyticsmadesimple.com/tutorials/preparing-instruction-datasets-alpaca-sharegpt-formatting/)
# License: MIT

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
