from openai import OpenAI

def call_openai(api_key, prompt):
    client = OpenAI(api_key=api_key)

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content