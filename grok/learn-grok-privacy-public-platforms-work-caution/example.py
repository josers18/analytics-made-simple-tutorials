# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Grok privacy: what to know before you use it for work (https://analyticsmadesimple.com/tutorials/learn-grok-privacy-public-platforms-work-caution/)
# License: MIT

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
