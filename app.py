"""Minimal Streamlit UI for the Northfield University help-desk agent."""

from pathlib import Path
import streamlit as st

from src.agent.loop import run_loop

st.set_page_config(page_title="Northfield University Help-Desk", page_icon="🎓")
st.title("🎓 Northfield University Help-Desk")
st.caption("Ask about fees, extensions, transcripts, exams, or hostel policies (each question runs independently).")

question = st.chat_input("Ask a question (e.g., I am S1001. Can I get my transcript?)")

if question:
    # Render only the current turn (each question is independent, no history).
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = run_loop(question)
        st.write(result["answer"])

        # Show cited sources and run metadata when available.
        sources = result.get("sources") or []
        reflection = result.get("reflection") or {}
        meta_parts = [f"Status: `{result.get('status', 'unknown')}`", f"Steps: `{result.get('steps', 0)}`"]
        if sources:
            meta_parts.append(f"Sources: {', '.join(f'`{s}`' for s in sources)}")
        if reflection:
            verdict = "PASS" if reflection.get("passed") else "FAIL"
            meta_parts.append(f"Reflection: `{verdict}`")
        st.caption(" | ".join(meta_parts))

        trace_files = [p for p in Path("traces").glob("*") if p.is_file()]
        newest_trace = max(trace_files, key=lambda p: p.stat().st_mtime, default=None)
        with st.expander("Reasoning trace"):
            if newest_trace is not None:
                st.caption(f"File: `{newest_trace.as_posix()}`")
                st.text(newest_trace.read_text(encoding="utf-8"))
            else:
                st.write("No trace file found in traces/.")
