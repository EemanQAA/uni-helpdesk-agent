"""Minimal Streamlit UI for the Northfield University help-desk agent."""

from pathlib import Path
import streamlit as st

from src.agent.loop import run_loop

st.set_page_config(page_title="Northfield University Help-Desk")
st.title("Northfield University Help-Desk")

question = st.chat_input("Ask about fees, extensions, transcripts, exams, or hostel...")

if question:
    # Render only the current turn (each question is independent, no history).
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = run_loop(question)
        st.write(result["answer"])

        trace_files = [p for p in Path("traces").glob("*") if p.is_file()]
        newest_trace = max(trace_files, key=lambda p: p.stat().st_mtime, default=None)
        with st.expander("Reasoning trace"):
            if newest_trace is not None:
                st.text(newest_trace.read_text(encoding="utf-8"))
            else:
                st.write("No trace file found in traces/.")
