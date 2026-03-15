import json
import re

def extract_json(llm_response: str):
    match = re.search(r"\{.*\}", llm_response, re.DOTALL)
    if match:
        data = json.loads(match.group())
        return data
    else:
        raise ValueError("No JSON found")