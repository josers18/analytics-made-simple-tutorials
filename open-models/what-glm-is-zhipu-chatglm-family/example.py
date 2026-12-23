# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is GLM? Zhipu AI's family of chat models explained (https://analyticsmadesimple.com/tutorials/what-glm-is-zhipu-chatglm-family/)
# License: MIT

# GLM name decoder. Paste the Slack label, tab title, or HF id.
# This is a checklist, not a quality score.

def decode_glm_label(label: str) -> list[str]:
    s = label.strip().lower()
    notes = []
    if any(x in s for x in ("chatglm3", "chatglm2", "chatglm-6b", "chatglm3-6b")):
        notes.append("Vintage ChatGLM file (2023-2024). Not GLM-5.x.")
    if "chatglm.cn" in s or "qingyan" in s or "清言" in s:
        notes.append("清言 consumer chat. Hosted. Same lab, not a GGUF.")
    if "chat.z.ai" in s or s in {"z.ai", "zai"}:
        notes.append("International chat/brand. Read the model id in the UI.")
    if "glm-5.2" in s or "glm_5.2" in s:
        notes.append("GLM-5.2 era. MIT weights: huggingface.co/zai-org/GLM-5.2")
    if "glm-5.3" in s or "glm_5.3" in s:
        notes.append("GLM-5.3 coding line. Confirm Coding Plan/API vs a file.")
    if "coding plan" in s or "zcode" in s:
        notes.append("Paid coding seat. Different receipt from a free chat tab.")
    if not notes:
        notes.append("Unknown. Open docs.z.ai and the HF card before you paste work.")
    return notes

print(decode_glm_label("THUDM/chatglm3-6b Q4 GGUF"))
print(decode_glm_label("glm-5.3 coding plan"))
