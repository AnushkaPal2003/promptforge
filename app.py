import streamlit as st

from ui.layout import render_header, render_sidebar
from core.runner import run_model
from core.comparator import compare_results
from utils.helpers import clean_prompt

render_header()
model, api_key = render_sidebar()

st.subheader("✍️ Enter Prompt Variations")

p1 = st.text_area("Prompt 1")
p2 = st.text_area("Prompt 2")
p3 = st.text_area("Prompt 3")

if st.button("🚀 Run Comparison"):

    prompts = [p1, p2, p3]
    prompts = [clean_prompt(p) for p in prompts if p.strip()]

    results = []

    for p in prompts:
        output = run_model(model, api_key, p)

        results.append({
            "prompt": p,
            "output": output
        })

    comparison = compare_results(results)

    st.subheader("📊 Results")

    for r in comparison:
        st.markdown(f"### 🔹 Prompt {r['id']}")
        st.markdown("**Prompt:**")
        st.write(r["prompt"])

        st.markdown("**Output:**")
        st.success(r["output"])

        st.markdown("---")