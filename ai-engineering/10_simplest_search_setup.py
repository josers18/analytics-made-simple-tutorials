# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: When you don't need LlamaIndex: simpler ways to build AI document search (https://analyticsmadesimple.com/tutorials/when-plain-scripts-or-product-rag-ui-is-enough/)
# License: MIT

def recommend_setup(doc_count, monthly_change_pct, must_stay_offline, needs_multi_step):
    """Score a document search project and suggest the simplest setup that fits."""
    score = 0
    reasons = []

    # 1. How many documents
    if doc_count > 1000:
        score += 3
        reasons.append("Over 1,000 files: you will want a saved index and a loading pipeline.")
    elif doc_count < 100:
        score -= 2
        reasons.append("Under 100 files: a short script or a ready-made tool can handle it.")

    # 2. How often they change
    if monthly_change_pct > 25:
        score += 2
        reasons.append("Over a quarter of the files change each month: automate loading.")

    # 3. Whether data may leave your network
    if must_stay_offline:
        score += 4
        reasons.append("Data must stay offline: run a local model, for example with Ollama.")

    # 4. Whether questions need several steps or tools
    if needs_multi_step:
        score += 3
        reasons.append("Questions need lookups or math: use an agent with tools.")

    if must_stay_offline:
        setup = "LlamaIndex with a local model"
    elif score <= 0 and not needs_multi_step:
        setup = "A ready-made tool (such as NotebookLM) or a plain Python script"
    elif score < 6 and not needs_multi_step:
        setup = "A small LlamaIndex pipeline (reader + vector index)"
    else:
        setup = "A full LlamaIndex build (LlamaParse, agents, a vector database)"

    return {"score": score, "setup": setup, "reasons": reasons}


# 52 policy PDFs that change about 2% a month, no offline rule, simple questions
result = recommend_setup(
    doc_count=52,
    monthly_change_pct=2,
    must_stay_offline=False,
    needs_multi_step=False,
)

print(f"Score: {result['score']}")
print(f"Suggested setup: {result['setup']}")
print("Why:")
for reason in result["reasons"]:
    print(f" - {reason}")
