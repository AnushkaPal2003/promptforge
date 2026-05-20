import time

def run_model(model, api_key, prompt):
    t0 = time.time()

    if model == "OpenAI":
        from llms.openai_model import call_openai
        text = call_openai(api_key, prompt)
    elif model == "Gemini":
        from llms.gemini_model import call_gemini
        text = call_gemini(api_key, prompt)
    elif model == "Groq":
        from llms.groq_model import call_groq
        text = call_groq(api_key, prompt)

    return {
        "text":     text,
        "tokens":   0,
        "time_sec": round(time.time() - t0, 2),
    }