# 🧪 PromptForge

> Compare how different prompts change LLM reasoning across models.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-red?style=flat-square&logo=streamlit)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-black?style=flat-square&logo=openai)
![Gemini](https://img.shields.io/badge/Google-Gemini-blue?style=flat-square&logo=google)
![Groq](https://img.shields.io/badge/Groq-LLaMA-orange?style=flat-square)

---

## Setup

```bash
# 1. Clone & activate venv
git clone https://github.com/AnushkaPal2003/promptforge.git
cd promptforge
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac/Linux

# 2. Install
pip install -r requirements.txt

# 3. Add API keys to .env
OPENAI_API_KEY=sk-...
GOOGLE_API_KEY=AIza-...
GROQ_API_KEY=gsk_...

# 4. Run
streamlit run app.py
```

---

## Structure

```
promptforge/
├── llms/          ← one file per AI provider
├── core/          ← comparison logic
├── ui/            ← layout only
├── utils/         ← helpers
└── app.py         ← connects everything
```

**Modular design** — swap a provider, change one file. Nothing else breaks.

---

## Features

- ⚡ Compare 3 prompts side-by-side in real time
- 🔀 Switch between OpenAI, Gemini & Groq instantly  
- 🧠 Memory-enabled multi-turn chat per session
- 📋 Comparison history saved locally

---

*Built at `localhost:8501` — every great product starts local.*