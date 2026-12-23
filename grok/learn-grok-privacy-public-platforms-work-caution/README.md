# Grok privacy: what to know before you use it for work

> Companion code for [Grok privacy: what to know before you use it for work](https://analyticsmadesimple.com/tutorials/learn-grok-privacy-public-platforms-work-caution/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs your own `user_feedback.json` input file.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Worked example: cleaning data on your own computer

Asking the AI to ignore the private details is a mistake. Once the data reaches their servers, the leak has already happened. The script below uses regular expressions (patterns that match text such as an email address) to strip out emails and phone numbers before it builds the prompt.

```python
import re
import json

def sanitize_text(text):
    # Regex to match standard email patterns
    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    text = re.sub(email_pattern, '[REDACTED_EMAIL]', text)
    
    # Regex to match basic phone number patterns
    phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
    text = re.sub(phone_pattern, '[REDACTED_PHONE]', text)
    
    return text

def process_logs_safely(file_path):
    with open(file_path, 'r') as file:
        raw_data = json.load(file)
        
    safe_data = []
    for entry in raw_data:
        safe_entry = {
            "id": entry.get("id"),
            "feedback": sanitize_text(entry.get("feedback", ""))
        }
        safe_data.append(safe_entry)
        
    return safe_data

# Example usage before sending to the xAI API
clean_logs = process_logs_safely('user_feedback.json')
safe_prompt = f"Analyze the sentiment of these user logs: {json.dumps(clean_logs)}"

# Now it is safe to send `safe_prompt` to the API
print(safe_prompt)
```

The script catches each message before it leaves, finds text that looks like an email or a phone number, and swaps it for a plain placeholder. By the time the data leaves your network, the personal details are gone. Small helper programs like this are what careful developers build as a matter of habit.

---

Full explanation: [Grok privacy: what to know before you use it for work](https://analyticsmadesimple.com/tutorials/learn-grok-privacy-public-platforms-work-caution/)
