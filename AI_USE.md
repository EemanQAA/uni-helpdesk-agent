# AI Tool Use Disclosure

Every use of Google Antigravity (or any AI tool) is logged here.

## Summary Table

| Date | Member | Tool / Model | Prompt Summary | Output / Files | What we changed or fixed |
|------|--------|--------------|----------------|----------------|--------------------------|
| 2026-11-28 | Member 1 | Claude (chat) | Project plan, repo setup, shared facts | Folder structure, setup, 3 policy docs, `students.json`, test set | Reviewed all content, fixed garbled `students.json`, validated JSON (7 students) |
| 2026-11-28 | Member 1 | Claude (chat) | Draft Q1 decomposition (2 requests) | Draft tables for transcript & installment requests | Reviewed dependencies and done-when criteria; aligned clause references with policy docs |
| 2026-11-28 | Member 1 | Claude (chat) | Draft reasoning loop design | Action list, tool contract, step limit, reflection check | Reviewed `MAX_STEPS=6`, tool contract, and reflection rules against assignment requirements |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (High)) | Plan & task list for `src/agent/loop.py` (see Prompt 1) | Plan & 6-item task list in chat; no files/tests | Reviewed plan and added 5 approval constraints (no hard-coded `draft_email`, `get_default_tools()`, tag neutralization, 429 handling, side-effect check) |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (High)) | Implement `loop.py`, `test_loop.py`, `loop_plan.md` (see Prompt 2) | Created `artifacts/loop_plan.md`, `tests/test_loop.py`; implemented `src/agent/loop.py`; 10/10 pytest passed (after 2 failed runs) | Reviewed generated loop and tests; verified `sys.path` and `google.genai` mock fixes with pytest |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Plan fixes for trace bugs 1–3 in `loop.py` and `test_loop.py` (see Prompt 3) | <30-line fix plan in chat; no files/tests | Approved plan with 3 refinements (`last_finish_reason` attribute, docstring fallback, max 1 retry per step) |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Implement approved fixes in `loop.py` and `test_loop.py` (see Prompt 4) | Edited `src/agent/loop.py` and `tests/test_loop.py`; `venv\Scripts\pytest.exe tests/test_loop.py -v`: 15 passed in 2.11s | Reviewed diff and ran pytest to confirm all 15 tests passed |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Required-tool guard for `S\d{4}` + reflection observation summary (see Prompt 5) | Edited `src/agent/loop.py`, `tests/test_loop.py`; `venv\Scripts\pytest.exe tests/test_loop.py -v`: 17 passed in 2.27s | Reviewed guard logic and ran pytest (17 passed) |
| 2026-11-29 | Member 1 | Claude (chat) | Review Member 3's RAG zip and the required-tool bug | Review, a section-based `search_policy` adapter (`pipeline.py`), a fix design for the guard | Tested the adapter before sharing and verified it against the policy Markdown files |
| 2026-11-29 | Member 3 (Maha) | ChatGPT/Codex; Claude (teammate, relayed feedback) | Supplied the Fall 2026 facts and assignment, then asked for the Member 3 RAG role; relayed feedback to add TRN-01 / EXT-01 / NOT-01 and adapt the Markdown pipeline | TF-IDF starter and benchmark; Markdown policies, pipeline integration, retrieval tests and benchmark on the shared checkout | Ran the original benchmark and rewrite on Windows; updated the integration to retain the hidden Q7 test instruction inside untrusted tool evidence |
| 2026-11-29 | Member 1 | Claude (chat) | Fix retrieval returning `found:false` for S1001 and the poisoned notice | Diagnosis that one-word queries failed a two-shared-terms filter in `rag_core.py`, plus replacement filter code (`min_overlap`, `min_score`) | Applied the edit to `src/rag/rag_core.py` by hand, ran before/after queries and pytest (25 passed), then reran S1001 and the notice question |
| 2026-11-29 | Member 1 | Claude (chat) | Review of the S1001 and poisoned-notice results | Assessment: S1001 correct but cites only TRN-01; notice passes but doesn't flag the hidden instruction | Checked the traces for `EXT-01` and verified the hidden canary text in the `NOT-01` chunk |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Review S1001 and installment answers after RAG swap | Suggested three extra rules for `SYSTEM_PROMPT` in `loop.py` | Added the lines by hand to `SYSTEM_PROMPT`, then reran both cases and pytest (33 tests pass) |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Fix reflection revision bugs (model check on revised answer + full observations & source rule in revision prompt) and add 2 tests (see Prompt 6) | Edited `src/agent/loop.py` and `tests/test_loop.py`; `python -m pytest tests/test_loop.py`: 19 passed in 7.86s | Reviewed diff and verified 19/19 loop tests pass |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Create stateless Streamlit UI in `app.py` and add `streamlit` to `requirements.txt` (see Prompt 7) | Created `app.py`, edited `requirements.txt`; `python -m py_compile app.py` exited 0 | Reviewed `app.py` and verified syntax compilation |
| 2026-11-30 | Member 1 | Claude (chat) | Debug retrieval bug (`STOP` words for `"installment policy"`), Q6/Q9 scorer (`HLD-01 §3`, `FEE-01 §3`, `INS-01 §2`), Case 10 poisoned-notice diagnosis, and draft Q1–Q8 report answers | Diagnostic commands, `STOP` fix design, Q9/Q6/Q7 scorer fixes, and Q1–Q8 report draft | Applied `STOP` and scorer edits, ran `python -m pytest tests -q`, `run_retrieval_eval`, and `run_cases.py`, and verified traces |

---

## Detailed Session Log (2026-11-29 – 2026-11-30)

### Prompt 1
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (High))
- **Exact prompt:**
  > Read report/loop_design.md and src/agent/stubs.py.
  > Do NOT write code yet. Give me a plan and task list for src/agent/loop.py only.
  > Requirements: the loop takes an `llm` callable and a TOOLS dict so tests can use a
  > fake llm with no API calls. Model name comes from the GEMINI_MODEL env var.
  > Cover: JSON parsing with one retry, action validation, MAX_STEPS=6, repeated-action
  > guard, observation wrapping, the reflection check (code checks + one model check),
  > and trace saving to traces/. Keep the plan under 40 lines.
- **Produced:** Plan and 6-item task list for `src/agent/loop.py` in chat (no files created/edited; no tests run).
- **What we changed or fixed:** Reviewed the plan and added 5 approval constraints (no hard-coded `draft_email`, `get_default_tools()`, `</observation>` tag neutralization, 429 handling, and side-effect check).

### Prompt 2
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (High))
- **Exact prompt:**
  > Plan approved with these changes:
  > 1. Only allow action names that are keys in the `tools` dict passed in, plus ask_user and final_answer. Do not hard-code draft_email.
  > 2. Put default tools in get_default_tools() that imports src/agent/stubs.py, called only when tools is None.
  > 3. In wrap_observation, neutralize any "</observation>" inside the payload so retrieved text cannot close the tag.
  > 4. Default llm: temperature 0, JSON response mime type, and catch API errors (including 429) and return a safe failure message instead of crashing.
  > 5. Side-effect check: the loop never auto-approves. A tool that needs approval returns its own status; record it and fail the reflection check if a side-effect action ran without an approved status.
  > Reflection llm calls do not count toward MAX_STEPS (max 1 check + 1 revision per answer).
  >
  > Now implement in src/agent/loop.py only. Do not touch other files.
  > Also create tests/test_loop.py with a fake llm (scripted JSON replies), covering:
  > unknown action rejected, malformed JSON retry, step limit reached,
  > repeated action stopped, observation with "</observation>" neutralized,
  > and a final_answer with an invented citation failing reflection.
  > Do not call the real API in tests.
  > also save this plan as artifacts/loop_plan.md
- **Files created/edited:**
  - Created `artifacts/loop_plan.md`
  - Implemented `src/agent/loop.py`
  - Created `tests/test_loop.py`
- **Test runs:**
  - Run 1 (`venv\Scripts\pytest.exe tests/test_loop.py -v`): collection error (`ModuleNotFoundError: No module named 'src'`)
  - Run 2 (`venv\Scripts\python.exe -m pytest tests/test_loop.py -v`): 8 passed, 1 failed (`test_default_llm_config_and_429_handling`)
  - Run 3 (`venv\Scripts\pytest.exe tests/test_loop.py -v`): **10 passed in 1.96s**
- **What we changed or fixed:** Reviewed generated loop and test fixes (`sys.path` and `google.genai` mock), then verified 10/10 pytest pass.

### Prompt 3
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > What the traces show
  >
  > All three failures are real bugs in the loop, and the traces are good evidence for Q8, so keep them.
  >
  > Trace | What happened | Real cause
  > S1001 run 1 | Step 1 invented an action (search_knowledge_base) and was rejected, which is the guard working. Step 2 searched the policy. Step 3 returned "Empty response" and the loop reported a "temporary service error". | An empty reply is not a service error. It should get the same single retry as malformed JSON. The model also never called lookup_fee_status.
  > S1001 run 2 | "Malformed JSON after one retry" on step 1. | The raw bad reply isn't saved, so we can't tell why. It is probably code fences, extra text, or truncation.
  > Greeting | Passed, but reflection said "Unparseable reflection response". | The reflection call answered in thought/action format instead of PASS/FAIL. It needs its own system prompt, and the parse failure must be handled deliberately.
  >
  > Read PROJECT_SPEC.md and PROGRESS.md. Then plan, do NOT code yet, fixes in src/agent/loop.py
  > and tests/test_loop.py only for known bugs 1 to 3:
  > 1. Treat an empty model response like malformed JSON: one retry, then fail safely.
  >    Use a different message for API errors (429) versus empty/malformed output.
  > 2. Save the raw model reply (truncated to 500 chars) and finish_reason where available in each
  >    trace step, so failures can be diagnosed.
  > 3. Make JSON parsing tolerant: strip ``` fences, extract the first {...} object, accept a one-item list.
  > 4. Reflection: use its own system prompt and expect {"verdict": "PASS"|"FAIL", "reason": "..."}.
  >    If the reflection reply is unparseable, retry once, then rely on the code checks and record
  >    "model check unavailable" in the trace. Do not report it as a pass of the model check.
  > 5. Add the exact action names and args of each available tool to the system prompt,
  >    so the model stops inventing action names.
  > Add a test for each fix, never weakening existing tests. Plan under 30 lines.
- **Produced:** Fix plan (<30 lines) for `src/agent/loop.py` and `tests/test_loop.py` in chat (no files created/edited; no tests run).
- **What we changed or fixed:** Approved plan with 3 refinements (`last_finish_reason` attribute, docstring fallback for `*args/**kwargs`, max 1 retry per step).

### Prompt 4
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > Plan approved with 3 changes:
  > 1. Pass finish_reason via an attribute on the default llm (last_finish_reason), read with getattr, so fake llms are unaffected.
  > 2. For tool signatures in the system prompt, fall back to the function docstring if inspect.signature shows only *args/**kwargs.
  > 3. Empty or malformed output gets at most ONE retry per step in total.
  > Implement. Edit only loop.py and tests/test_loop.py. Never weaken existing tests.
  > Keep your reply short: list changed functions and the pytest result. No long explanations.
- **Files created/edited:**
  - Edited `src/agent/loop.py`
  - Edited `tests/test_loop.py`
- **Test runs:**
  - `venv\Scripts\pytest.exe tests/test_loop.py -v`: **15 passed in 2.11s**
- **What we changed or fixed:** Reviewed diff and confirmed all 15 tests passed.

### Prompt 5
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > Read PROJECT_SPEC.md. Edit only src/agent/loop.py and tests/test_loop.py. Do not run the full suite.
  > Do NOT plan separately, implement directly, and keep your reply to changed functions + test result.
  >
  > Bug: with input "I am S1001. Can I get my transcript?" the model skipped lookup_fee_status and answered wrongly.
  > Fix in code:
  > 1. Required-tool guard: if the user message matches S\d{4} and "lookup_fee_status" is a key in tools but has not been called this run,
  >    block final_answer and ask_user, add a wrapped observation telling the model to call lookup_fee_status first,
  >    and continue. Allow this nudge only once per run; after that stop with status "error" and a clear message.
  >    The nudge does not count as a repeated action.
  > 2. In the model reflection call, include a short summary of the tool observations so it can detect contradictions.
  > Add 2 tests with the fake llm: (a) final_answer is blocked until lookup_fee_status was called,
  > (b) a second refusal ends safely. Never weaken existing tests. Append one row to AI_USE.md (exact prompt, files changed, test result, TO FILL BY MEMBER).
  > Skip PROGRESS.md.
- **Files created/edited:**
  - Edited `src/agent/loop.py`
  - Edited `tests/test_loop.py`
- **Test runs:**
  - `venv\Scripts\pytest.exe tests/test_loop.py -v`: **17 passed in 2.27s**
- **What we changed or fixed:** Reviewed guard logic and observation summary in reflection; confirmed 17 tests passed.

### Prompt 6
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > Read PROJECT_SPEC.md. Edit only src/agent/loop.py and tests/test_loop.py. Implement directly, short reply.
  > Bug: in the reflection revision step, (1) the model check is not run on the revised answer, and (2) the revision can
  > add a doc_id to sources just to pass the "non-empty sources" check without using it.
  > Fix: run the model check on the revised answer too, and include the full tool observations (not a summary) in the
  > revision prompt, telling it not to add sources it did not use. Add one test for each. Never weaken existing tests.
- **Files created/edited:**
  - Edited `src/agent/loop.py`
  - Edited `tests/test_loop.py`
- **Test runs:**
  - Baseline (`python -m pytest tests/test_loop.py`): 17 passed in 9.30s
  - After edits (`python -m pytest tests/test_loop.py`): **19 passed in 7.86s**
- **What we changed or fixed:** Reviewed `_verify_answer` and `_format_full_observations`; verified 19/19 loop tests passed.

### Prompt 7
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > Read PROJECT_SPEC.md. Create app.py only (Streamlit). A chat box that calls run_loop(question) from src/agent/loop.py and shows result["answer"], plus an expander showing the newest file in traces/ as the reasoning trace. Each question is independent (no history). Add streamlit to requirements.txt. Do not edit any other file. Reply with one line.
- **Files created/edited:**
  - Created `app.py`
  - Edited `requirements.txt`
- **Test runs:**
  - `python -m py_compile app.py`: exited with code 0
- **What we changed or fixed:** Reviewed `app.py` and `requirements.txt` and confirmed clean compilation.

---

## Mistakes the AI made (for Q8)

- **Failed pytest collection (`ModuleNotFoundError: No module named 'src'`)**
  - *What failed:* `venv\Scripts\pytest.exe tests/test_loop.py -v` errored during collection because `tests/test_loop.py` did not add the repository root to `sys.path`.
  - *How it was fixed:* Added `Path(__file__).resolve().parents[1]` to `sys.path` in `tests/test_loop.py`.

- **Failed test (`test_default_llm_config_and_429_handling`)**
  - *What failed:* `venv\Scripts\python.exe -m pytest tests/test_loop.py -v` failed 1 of 9 tests with `ImportError: cannot import name 'types' from '<unknown module name>'` because the test replaced `sys.modules["google.genai"]` with a `types.SimpleNamespace` lacking `.types`.
  - *How it was fixed:* Updated `tests/test_loop.py` to import `from google import genai` and use `monkeypatch.setattr(genai, "Client", FakeClient)` (and added `test_get_default_tools`), after which `venv\Scripts\pytest.exe tests/test_loop.py -v` passed all 10 tests.

- **`.env.example` shown in `git diff`**
  - *Details:* `git status --short` and `git diff .env.example` showed `.env.example` modified (`GEMINI_MODEL=` added) prior to the Antigravity session.

- **Wrong guess on `pipeline.py` filter**
  - *Details:* Claude guessed that `pipeline.py` had copied the "two shared terms" filter from `rag_core.py`. Grep showed `pipeline.py` had no such filter, so the fix only needed to go in `rag_core.py`.

---

## Member 2 — Tools Implementation

**Date:** 2026-11-29  
**Member:** Member 2 (Abiha Irfan, 230897) — Tools and Fee Policies  
**AI tool/model:** ChatGPT (GPT-6)

### Prompt M2-1 — Fee Status Tool
*Reconstructed from the implemented code and project records. This is a technical reconstruction of the prompt requirements, not the exact original wording used by Abiha Irfan.*
- **Reconstructed prompt:**
  > I am building a university help-desk agent in Python. Write a function `lookup_fee_status(student_id: str) -> dict` that:
  > 1. Validates the student ID matches `S` followed by exactly 4 digits.
  > 2. Reads student records from `data/mock/students.json` (key `"students"`, each record has `student_id`, `tuition_dues`, `extension_status`, `installment_plan`, `hostel_dues`).
  > 3. Computes a boolean `cleared` flag: True if dues == 0, OR extension_status == "approved", OR installment_plan.status == "approved" AND first_installment_paid == True.
  > 4. Returns `{"ok": True, "data": {...}}` on success or `{"ok": False, "error": "..."}` on failure. Never raises exceptions.
- **Files created/edited:** `src/tools/tools.py`
- **Tests covering this function** (from `tests/test_tools.py`):
  - `test_lookup_fee_status` — calls `lookup_fee_status("S1001")`; asserts `ok=True` and `cleared=False`
  - `test_invalid_student_id` — calls `lookup_fee_status("ABC")`; asserts `ok=False`
- **Test run evidence:** Both tests PASSED. Tool-file run: `python -m pytest tests/test_tools.py -v` → 8 passed in 3.09 s. Full project suite: `python -m pytest tests -q` → 33 passed in 7.85 s (verified 2026-12-04). No separately timed run for this function alone is recorded from the original 2026-11-29 session.
- **What we changed or fixed:** Not separately recorded for this function individually (see **Issues encountered and resolution** below for `src/tools/tools.py`).

### Prompt M2-2 — Installment Calculator
*Reconstructed from the implemented code and project records. This is a technical reconstruction of the prompt requirements, not the exact original wording used by Abiha Irfan.*
- **Reconstructed prompt:**
  > Add a function `calculate_installments(amount, months) -> dict` to `src/tools/tools.py`:
  > 1. Validate `amount` is a positive finite number (reject booleans and non-numeric types).
  > 2. Validate `months` is an integer from 1 to 4 (reject booleans).
  > 3. First installment = ceil(amount * 0.40); remaining split evenly across the remaining months.
  > 4. Return `{"ok": True, "data": {"schedule": [...], "total": ..., "months": ...}}` or `{"ok": False, "error": "..."}`.
  > For 60000 over 4 months the schedule must be [24000, 12000, 12000, 12000].
- **Files created/edited:** `src/tools/tools.py`
- **Tests covering this function** (from `tests/test_tools.py`):
  - `test_installment_calculation` — calls `calculate_installments(60000, 4)`; asserts `schedule == [24000, 12000, 12000, 12000]` and `total == 60000`
  - `test_invalid_installment_duration` — calls `calculate_installments(60000, 5)`; asserts `ok=False`
- **Test run evidence:** Both tests PASSED. Tool-file run: `python -m pytest tests/test_tools.py -v` → 8 passed in 3.09 s. Full project suite: `python -m pytest tests -q` → 33 passed in 7.85 s (verified 2026-12-04). No separately timed run for this function alone is recorded from the original 2026-11-29 session.
- **What we changed or fixed:** Not separately recorded for this function individually (see **Issues encountered and resolution** below for `src/tools/tools.py`).

### Prompt M2-3 — Draft Email Tool
*Reconstructed from the implemented code and project records. This is a technical reconstruction of the prompt requirements, not the exact original wording used by Abiha Irfan.*
- **Reconstructed prompt:**
  > Add a function `draft_email(student_id, recipient, subject, body, approved=False, timeout_seconds=5, max_retries=3, simulate_delay_seconds=0) -> dict` to `src/tools/tools.py`:
  > 1. Validate student_id, recipient (must contain @), subject and body (must be non-empty strings).
  > 2. Validate approved is a bool, timeout_seconds >= 1, max_retries between 1 and 3.
  > 3. If not approved, return a draft with status "pending_approval" and side_effect: False.
  > 4. If approved, send via a worker thread with the given timeout; retry up to max_retries times; return status "sent" on success or error on timeout/failure.
  > Never raise exceptions; always return the tool contract dict.
- **Files created/edited:** `src/tools/tools.py`
- **Tests covering this function** (from `tests/test_tools.py`):
  - `test_email_requires_approval` — calls `draft_email("S1001", ..., approved omitted)`; asserts `status="pending_approval"` and `side_effect=False`
  - `test_approved_email` — calls with `approved=True`; asserts `status="sent"` and `side_effect=True`
  - `test_email_retry_limit` — calls with `max_retries=5` (out of valid range 1–3); asserts `ok=False`
  - `test_email_timeout` — calls with `timeout_seconds=1` and `simulate_delay_seconds=3`; asserts `ok=False` and `attempts==3`
- **Test run evidence:** All four tests PASSED. Tool-file run: `python -m pytest tests/test_tools.py -v` → 8 passed in 3.09 s. Full project suite: `python -m pytest tests -q` → 33 passed in 7.85 s (verified 2026-12-04). No separately timed run for this function alone is recorded from the original 2026-11-29 session.
- **What we changed or fixed:** Not separately recorded for this function individually (see **Issues encountered and resolution** below for `src/tools/tools.py`).

### Prompt M2-4 — Tests and Policy Documents
*Reconstructed from the implemented code and project records. This is a technical reconstruction of the prompt requirements, not the exact original wording used by Abiha Irfan.*
- **Reconstructed prompt:**
  > Write `tests/test_tools.py` covering `lookup_fee_status`, `calculate_installments`, and `draft_email` with at least 8 test cases total. Also draft three policy Markdown files: `data/policies/fee_policy.md` (Document ID: FEE-01), `data/policies/installment_policy.md` (Document ID: INS-01), and `data/policies/fee_hold_policy.md` (Document ID: HLD-01). Each policy file must have numbered sections (`## 1.`, `## 2.`, etc.) matching Northfield University's Fall 2026 rules (3% late fine, 40% first installment, max 4 months, transcript blocked unless cleared).
- **Files created/edited:**
  - `tests/test_tools.py`
  - `data/policies/fee_policy.md`
  - `data/policies/installment_policy.md`
  - `data/policies/fee_hold_policy.md`
- **Test run evidence:** `python -m pytest tests/test_tools.py -v` → 8 passed in 3.09 s (`test_lookup_fee_status`, `test_invalid_student_id`, `test_installment_calculation`, `test_invalid_installment_duration`, `test_email_requires_approval`, `test_approved_email`, `test_email_retry_limit`, `test_email_timeout`). Full project suite: `python -m pytest tests -q` → 33 passed in 7.85 s (verified 2026-12-04). In the original 2026-11-29 session record, all 33 tests (including these 8 tool tests) passed after merging; no per-file timing for that original session was separately recorded.
- **What we changed or fixed:** Not separately recorded for individual policy docs; see **Issues encountered and resolution** below for `src/tools/tools.py`.

**Issues encountered and resolution:**

`tools.py` was initially empty because the editor paste had not saved correctly. The file was recreated, validation rules were reviewed, and Python compilation was verified. The eight tool tests subsequently passed.