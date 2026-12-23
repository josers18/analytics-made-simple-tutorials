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

## Code by article

- [How to combine meaning search and keyword search for better AI document search](https://analyticsmadesimple.com/tutorials/embedding-models-for-rag-dense-sparse-hybrid/): [code](./embedding-models-for-rag-dense-sparse-hybrid/)
- [How to give an AI coding assistant the right files and context](https://analyticsmadesimple.com/tutorials/context-packing-repos-files-and-memory/): [code](./context-packing-repos-files-and-memory/)
- [How to install LlamaIndex and build a script that answers questions about your files](https://analyticsmadesimple.com/tutorials/install-llamaindex-first-ask-my-folder-path/): [code](./install-llamaindex-first-ask-my-folder-path/)
- [How to keep an AI agent from running away, leaking secrets, or deleting files](https://analyticsmadesimple.com/tutorials/safety-runaway-loops-secrets-and-destructive-commands/): [code](./safety-runaway-loops-secrets-and-destructive-commands/)
- [How to make an AI agent ask before it runs commands on your computer](https://analyticsmadesimple.com/tutorials/tools-permissions-and-approve-before-it-runs/): [code](./tools-permissions-and-approve-before-it-runs/)
- [What Is LlamaIndex? The Data Framework for Connecting LLMs to Your Files](https://analyticsmadesimple.com/tutorials/what-llamaindex-is-data-framework-not-a-chatbot/): [code](./what-llamaindex-is-data-framework-not-a-chatbot/)
- [What is RAG? How AI answers questions from your own documents](https://analyticsmadesimple.com/tutorials/rag-in-one-picture-retrieve-then-answer/): [code](./rag-in-one-picture-retrieve-then-answer/)
- [How do LlamaIndex agents answer questions that need documents, databases, and math?](https://analyticsmadesimple.com/tutorials/llamaindex-agents-and-tools-light/): [code](./llamaindex-agents-and-tools-light/)
- [How to turn complex PDFs and tables into clean data with LlamaParse](https://analyticsmadesimple.com/tutorials/simple-pipeline-for-pdfs-and-notes-llamaindex/): [code](./simple-pipeline-for-pdfs-and-notes-llamaindex/)
- [How LlamaIndex organizes your documents into nodes, indexes, and query engines](https://analyticsmadesimple.com/tutorials/documents-indexes-query-engines-in-human-words/): [code](./documents-indexes-query-engines-in-human-words/)
- [What is Rattle, Anthropic's language for proving that AI-written code is correct?](https://analyticsmadesimple.com/tutorials/anthropic-rattle-language-proved-correct-ai-code/): [code](./anthropic-rattle-language-proved-correct-ai-code/)
