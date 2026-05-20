from llms.openai_model import call_openai
from llms.groq_model import call_groq
from llms.gemini_model import call_gemini

def run_model(model, api_key, prompt):

    if model == "OpenAI":
        return call_openai(api_key, prompt)

    elif model == "Groq":
        return call_groq(api_key, prompt)

    elif model == "Gemini":
        return call_gemini(api_key, prompt)

    return "Invalid model selected"