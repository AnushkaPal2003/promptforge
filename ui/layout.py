import streamlit as st

def render_header():
    st.set_page_config(page_title="PromptLens Pro", layout="wide")

    st.title("🧠 PromptForge")
    st.caption("Compare how different prompts change LLM reasoning across models")

def render_sidebar():

    st.sidebar.header("⚙️ Settings")

    model = st.sidebar.selectbox(
        "Choose Model",
        ["OpenAI", "Groq", "Gemini"]
    )

    api_key = st.sidebar.text_input("Enter API Key", type="password")

    st.sidebar.info("🔒 API key is used only in this session")

    return model, api_key