# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to connect LlamaIndex to a local Ollama model or a hosted AI service (https://analyticsmadesimple.com/tutorials/connecting-local-model-vs-hosted-api-llamaindex/)
# License: MIT

from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding

# 1. Use a local chat model through Ollama (it listens on localhost:11434)
Settings.llm = Ollama(
    model="qwen3.5:9b",
    request_timeout=120.0,  # local models can be slow; wait up to 2 minutes
    temperature=0.1,
)

# 2. Use a local embedding model, also through Ollama
Settings.embed_model = OllamaEmbedding(
    model_name="nomic-embed-text",
    base_url="http://localhost:11434",
)

# 3. Create a sample private document in a local folder
DATA_DIR = Path("./hr_policies")
DATA_DIR.mkdir(parents=True, exist_ok=True)
sample_file = DATA_DIR / "Remote_Work_Policy.txt"
sample_file.write_text(
    "Section 4.2: Employees may work remotely up to three days per week "
    "with manager approval. Equipment requests must be submitted through "
    "the IT portal at least ten business days in advance."
)

reader = SimpleDirectoryReader(input_dir=str(DATA_DIR))
documents = reader.load_data()
print(f"Loaded {len(documents)} document(s) from this computer.")

# 4. Build the index with local embeddings
print("Computing embeddings locally through Ollama...")
index = VectorStoreIndex.from_documents(documents)

# 5. Ask a question
query_engine = index.as_query_engine(similarity_top_k=1)
query = "How many days a week can I work remotely?"
print(f"\nQuestion: {query}")
response = query_engine.query(query)

# 6. Show the answer and where it came from
print("\n--- Answer ---")
print(response.response)

print("\n--- Source ---")
for node in response.source_nodes:
    print(f"File: {node.metadata.get('file_name')} | Score: {node.score:.4f}")
