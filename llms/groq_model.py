import requests

def call_groq(api_key, prompt):
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": prompt}]
    }

    res = requests.post(url, json=payload, headers=headers)
    return res.json()["choices"][0]["message"]["content"]