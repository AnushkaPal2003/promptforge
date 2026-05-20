import requests

def call_gemini(api_key, prompt):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}

    res = requests.post(url, json=payload)
    data = res.json()

    # See exactly what came back
    print(data)

    # Handle errors gracefully
    if "error" in data:
        return f"Gemini Error: {data['error']['message']}"

    return data["candidates"][0]["content"]["parts"][0]["text"]