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

    if not api_key:
        st.error("Please enter your API key in the sidebar.")
        st.stop()

    prompts = [p1, p2, p3]
    prompts = [clean_prompt(p) for p in prompts if p.strip()]

    if len(prompts) < 2:
        st.warning("Please enter at least 2 prompts.")
        st.stop()

    results = []

    for p in prompts:
        with st.spinner(f"Running on {model}..."):
            output = run_model(model, api_key, p)
            results.append({
                "prompt":   p,
                "output":   output["text"],
                "tokens":   output["tokens"],
                "time_sec": output["time_sec"],
            })

    comparison = compare_results(results)

    st.subheader("📊 Results")

    for r in comparison:
        st.markdown(f"### 🔹 Prompt {r['id']}")
        st.markdown("**Prompt:**")
        st.code(r["prompt"], language=None)
        st.markdown("**Output:**")
        st.success(r["output"])

        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Words",     r["word_count"])
        c2.metric("Sentences", r["sentences"])
        c3.metric("Tone",      r["tone"])
        c4.metric("Tokens",    r["tokens"])
        c5.metric("Time",      f"{r['time_sec']}s")

        st.divider()