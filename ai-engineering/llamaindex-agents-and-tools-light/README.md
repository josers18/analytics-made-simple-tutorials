# How do LlamaIndex agents answer questions that need documents, databases, and math?

> Companion code for [How do LlamaIndex agents answer questions that need documents, databases, and math?](https://analyticsmadesimple.com/tutorials/llamaindex-agents-and-tools-light/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Hands-on code: building a multi-tool ReAct agent

Here is the full script:

```python
import asyncio
import os
import sys

from llama_index.core import Document, Settings, VectorStoreIndex
from llama_index.core.agent.workflow import ReActAgent, ToolCallResult
from llama_index.core.tools import FunctionTool, QueryEngineTool
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.llms.openai import OpenAI

if not os.environ.get("OPENAI_API_KEY"):
    sys.exit("Set OPENAI_API_KEY first.")

# Name both models, so LlamaIndex does not fall back to its older defaults
Settings.llm = OpenAI(model="gpt-6-luna")
Settings.embed_model = OpenAIEmbedding(model="text-embedding-3-small")

# 1. A short contract, indexed so the agent can search it
contract_text = (
    "Master Transit Agreement Section 12.4: Cold Chain Excursion Remedies. "
    "If refrigerated cargo temperature exceeds the contracted limit by more than 1.5C, "
    "the buyer may reject delivery immediately. "
    "The carrier owes a penalty of a $500 base fee "
    "plus $250 for each whole degree Celsius over the contracted limit."
)
contract_index = VectorStoreIndex.from_documents([Document(text=contract_text)])
contract_tool = QueryEngineTool.from_defaults(
    query_engine=contract_index.as_query_engine(similarity_top_k=1),
    name="contract_search",
    description="Searches the freight contract for temperature rules, "
    "rejection rights, and penalty formulas.",
)


# 2. Two plain Python functions, wrapped as tools
def get_shipment_telemetry(shipment_id: str) -> dict:
    """Return the highest temperature recorded for a shipment and its limit."""
    database = {
        "84920": {"max_recorded_temp_c": 4.2, "contract_limit_c": 2.0},
        "91044": {"max_recorded_temp_c": 1.8, "contract_limit_c": 2.0},
    }
    return database.get(shipment_id, {"error": "Shipment ID not found"})


def calculate_penalty(degrees_over_limit: float) -> float:
    """Penalty in dollars: $500 base plus $250 per whole degree over the limit."""
    return 500.0 + int(degrees_over_limit) * 250.0


tools = [
    contract_tool,
    FunctionTool.from_defaults(fn=get_shipment_telemetry),
    FunctionTool.from_defaults(fn=calculate_penalty),
]

# 3. The agent: a small OpenAI model plus the three tools
agent = ReActAgent(tools=tools, llm=Settings.llm)

QUESTION = (
    "The customer refused delivery of shipment 84920 because it arrived too warm. "
    "Were they allowed to refuse it, and what penalty do we owe?"
)


async def main():
    # 4. Run the agent, print each tool call, then the final answer
    handler = agent.run(user_msg=QUESTION, max_iterations=10)
    async for event in handler.stream_events():
        if isinstance(event, ToolCallResult):
            print(f"Tool: {event.tool_name}({event.tool_kwargs})")
            print(f"  returned: {event.tool_output}")
    response = await handler
    print("\nAnswer:", response)


asyncio.run(main())
```

In plain words: step 1 indexes the contract and wraps that search as a tool with a clear description. Step 2 defines two ordinary functions. The agent reads their docstrings, the short descriptions under each function name, to decide when to call them. Step 3 builds the agent with a small OpenAI model. Step 4 runs it, prints every tool call and what came back, and then prints the answer. `max_iterations=10` stops the loop if the agent goes round in circles.

---

Full explanation: [How do LlamaIndex agents answer questions that need documents, databases, and math?](https://analyticsmadesimple.com/tutorials/llamaindex-agents-and-tools-light/)
