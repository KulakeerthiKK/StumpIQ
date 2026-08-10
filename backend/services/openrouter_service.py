import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

def get_ai_response(prompt: str) -> str:
    """
    Sends a prompt to OpenRouter API and returns the AI response text.
    Throws Exception on failure so the caller can catch and handle it.
    """
    if not OPENROUTER_API_KEY or OPENROUTER_API_KEY == "your_openrouter_api_key":
        raise Exception("OpenRouter API Key is missing or invalid.")
    
    if not OPENROUTER_MODEL or OPENROUTER_MODEL == "your_model_name":
        raise Exception("OpenRouter Model is missing or invalid.")
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": OPENROUTER_MODEL,
        "messages": [
            {"role": "system", "content": "You are a cricket expert AI assisting with cricket analytics and player comparisons."},
            {"role": "user", "content": prompt}
        ]
    }
    
    response = requests.post(OPENROUTER_URL, headers=headers, json=payload)
    
    if response.status_code != 200:
        raise Exception(f"OpenRouter API Error: {response.status_code} - {response.text}")
        
    data = response.json()
    if "choices" in data and len(data["choices"]) > 0:
        return data["choices"][0]["message"]["content"]
    
    raise Exception("Invalid response format from OpenRouter.")
