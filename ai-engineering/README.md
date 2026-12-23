# AI engineering

| Topic | What you get | File |
|---|---|---|
| Schema-bound SQL prompt | Text you paste | [01_prompt_patterns_for_data.md](./01_prompt_patterns_for_data.md) |
| Three real APIs | OpenAI, xAI, or Anthropic, one call each | [02_llm_api_unified_client.py](./02_llm_api_unified_client.py) |
| SQLite cosine search | Hand-written vectors stored in SQLite and ranked in Python | [03_vector_search_sqlite.py](./03_vector_search_sqlite.py) |
| Read-only warehouse MCP server | A Postgres MCP server for Claude behind a read-only login, with a SELECT-only check, a row cap and a query log ([article](https://analyticsmadesimple.com/tutorials/mcp-data-warehouse-read-only-ai-access/)) | [04_read_only_warehouse_mcp_server.py](./04_read_only_warehouse_mcp_server.py) · [walkthrough](./04_read_only_warehouse_mcp_server.md) |

## More tutorials

- [What is WebMCP? How a new browser feature lets AI agents use websites](https://analyticsmadesimple.com/tutorials/what-is-webmcp-ai-agents-website-tools/): [walkthrough](./05_webmcp_order_tools.md), [`05_webmcp_order_tools.js`](./05_webmcp_order_tools.js)
- [How to stay safe when you download AI models from Hugging Face](https://analyticsmadesimple.com/tutorials/hugging-face-hub-safety-secrets-pickles-spaces-licenses/): [walkthrough](./06_hub_security_check.md), [`06_hub_security_check.py`](./06_hub_security_check.py)
- [What does fine-tuning an AI model actually do?](https://analyticsmadesimple.com/tutorials/what-fine-tuning-actually-does-weights-prompts-rag/): [walkthrough](./07_prompt_cost.md), [`07_prompt_cost.py`](./07_prompt_cost.py)
- [What are LoRA and QLoRA, and how do they make fine-tuning cheaper?](https://analyticsmadesimple.com/tutorials/lora-and-qlora-demystified-rank-alpha-quantization/): [walkthrough](./08_lora_parameter_audit.md), [`08_lora_parameter_audit.py`](./08_lora_parameter_audit.py)
- [How to prepare a dataset for fine-tuning an AI model](https://analyticsmadesimple.com/tutorials/preparing-instruction-datasets-alpaca-sharegpt-formatting/): [walkthrough](./09_prepare_dataset.md), [`09_prepare_dataset.py`](./09_prepare_dataset.py), [`09_train_step.py`](./09_train_step.py)
- [When you don't need LlamaIndex: simpler ways to build AI document search](https://analyticsmadesimple.com/tutorials/when-plain-scripts-or-product-rag-ui-is-enough/): [walkthrough](./10_simplest_search_setup.md), [`10_simplest_search_setup.py`](./10_simplest_search_setup.py)
