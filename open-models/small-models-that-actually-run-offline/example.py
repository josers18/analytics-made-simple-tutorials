# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Small Models That Actually Run Offline (https://analyticsmadesimple.com/tutorials/small-models-that-actually-run-offline/)
# License: MIT

import json
import time
from llama_cpp import Llama

MODEL_PATH = "models/Qwen3.5-2B-Q4_K_M.gguf"   # downloaded once, then no internet needed

readings = {
    "turbine": "T-48",
    "main_bearing_temp_c": 84.6,
    "normal_bearing_temp_c": 55,
    "gearbox_vibration_mm_s": 11.2,
    "normal_gearbox_vibration_mm_s": 4.0,
    "oil_pressure_bar": 1.3,
    "normal_oil_pressure_bar": 2.5,
}

# Run on the processor only, with four threads, to keep power low.
llm = Llama(model_path=MODEL_PATH, n_ctx=2048, n_threads=4, n_gpu_layers=0, verbose=False)

start = time.time()
reply = llm.create_chat_completion(
    messages=[
        {"role": "system", "content": "You check wind turbine sensor readings. Reply only with JSON "
         "with the keys status (OK, WARNING, or CRITICAL), likely_cause, and next_step."},
        {"role": "user", "content": json.dumps(readings)},
    ],
    temperature=0,
    max_tokens=200,
    response_format={"type": "json_object"},   # llama.cpp only allows valid JSON
)
answer = json.loads(reply["choices"][0]["message"]["content"])
print(json.dumps(answer, indent=2, ensure_ascii=False))
print(f"answered in {time.time() - start:.1f} seconds, no network used")
