import requests
from prompt import build_prompt

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "mistral"

def analyze_request(request_text):
    prompt = build_prompt(request_text)
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        result = response.json()
        return result.get("response", "No response from model.")
    except Exception as e:
        return f"Error contacting Ollama: {str(e)}\n\nRun: ollama serve"
