# Project Progress

## Completed
- **Member 1 — Eeman Qamar (233097) — Agent Brain & UI:**
  - [x] Hand-written ReAct loop in `src/agent/loop.py` (`MAX_STEPS=6`, JSON retry, action allowlist, `<observation>` neutralization, repeated-action guard, `S\d{4}` required-tool guard, reflection code + model checks + revision)
  - [x] Offline unit tests in `tests/test_loop.py`
  - [x] Stateless Streamlit UI in `app.py` with reasoning trace expander (`streamlit` in `requirements.txt`)
  - [x] Q1–Q8 assignment answers drafted and verified in `report/assignment_answers.md`
- **Member 2 — Abiha Irfan (230897) — Tools & Fee Policies:**
  - [x] Policy docs: `FEE-01`, `INS-01`, `HLD-01`
  - [x] Tools with code validation & approval/timeout/retry: `lookup_fee_status()`, `calculate_installments()`, `draft_email()`
  - [x] Automated tool tests in `tests/test_tools.py`
- **Member 3 — Maha Amber (233106) — RAG & Policies:**
  - [x] Policy docs: `EXT-01`, `TRN-01`, `NOT-01` (poisoned notice with canary)
  - [x] Section-based TF-IDF retrieval & query rewrite/retry in `src/rag/rag_core.py` and `src/rag/pipeline.py`
  - [x] Q6 chunking evaluation (`tests/run_retrieval_eval.py`) & Q7 10-case runs (`run_cases.py`)
- **Integration & Testing:**
  - [x] `python -m pytest tests -q`: 33 passed

## Remaining Before Submission
- [ ] Member 2 to add her exact ChatGPT prompts to `AI_USE.md`
- [ ] Export `report/assignment_answers.md` to PDF (max 5 pages)
- [ ] Record 5-minute demo video
- [ ] Final git commit & push
