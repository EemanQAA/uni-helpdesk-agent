# AI Tool Use Disclosure

Every use of Google Antigravity (or any AI tool) is logged here.

## Summary Table

| Date | Member | Tool / Model | Prompt Summary | Output / Files | What we changed or fixed |
|------|--------|--------------|----------------|----------------|--------------------------|
| 2026-11-28 | Member 1 | Claude (chat) | Project plan, repo setup, shared facts | Folder structure, setup, 3 policy docs, `students.json`, test set | Reviewed all content, fixed garbled `students.json`, validated JSON (7 students) |
| 2026-11-28 | Member 1 | Claude (chat) | Draft Q1 decomposition (2 requests) | Draft tables for transcript & installment requests | [e.g. reworded scenario, adjusted subgoals, re-check clause refs] |
| 2026-11-28 | Member 1 | Claude (chat) | Draft reasoning loop design | Action list, tool contract, step limit, reflection check | [e.g. changed MAX_STEPS or rules, simplified reflection check] |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (High)) | Plan & task list for `src/agent/loop.py` (see Prompt 1) | Plan & 6-item task list in chat; no files/tests | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (High)) | Implement `loop.py`, `test_loop.py`, `loop_plan.md` (see Prompt 2) | Created `artifacts/loop_plan.md`, `tests/test_loop.py`; implemented `src/agent/loop.py`; 10/10 pytest passed (after 2 failed runs) | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Log session prompts & mistakes in `AI_USE.md` (see Prompt 3) | Updated `AI_USE.md` only | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Required-tool guard for `S\d{4}` + reflection observation summary (see Prompt 3b) | Edited `src/agent/loop.py`, `tests/test_loop.py`, `AI_USE.md`; `venv\Scripts\pytest.exe tests/test_loop.py -v`: 17 passed in 2.27s | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Claude (chat) | Asked to review Member 3's RAG zip and the required-tool bug | Review, a section-based search_policy adapter (pipeline.py), a fix design for the guard | Tested the adapter before sharing; [TO FILL: what you changed] |
| 2026-11-29 | Member 3 (Maha) | ChatGPT/Codex; Claude (teammate, relayed feedback) | Supplied the Fall 2026 facts and assignment, then asked for the Member 3 RAG role. Relayed Claude feedback to disclose AI use, add TRN-01 / EXT-01 / NOT-01, adapt the shared Markdown pipeline, and run the real ten-question benchmark and tests. Follow-up asked to keep the hidden notice retrievable and push a PR. Claude's original input was not supplied. | TF-IDF starter and benchmark; Markdown policies, pipeline integration, retrieval tests and benchmark on the shared checkout. Claude supplied the relayed integration feedback. | Ran the original benchmark and rewrite on Windows. Updated the integration to retain the hidden Q7 test instruction inside untrusted tool evidence. Shared checkout lacks two expected policy files. Antigravity was not run for this contribution. |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Fix reflection revision bugs (model check on revised answer + full observations & source rule in revision prompt) and add 2 tests (see Prompt 4) | Edited `src/agent/loop.py` and `tests/test_loop.py`; `python -m pytest tests/test_loop.py`: 19 passed in 7.86s | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Create stateless Streamlit UI in `app.py` and add `streamlit` to `requirements.txt` (see Prompt 5) | Created `app.py`, edited `requirements.txt`; `python -m py_compile app.py` exited 0 | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Check whether `AI_USE.md` was updated, then log all Antigravity use from this session (see Prompts 6–7) | Updated `AI_USE.md` | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Add any missing AI use entries to `AI_USE.md` (see Prompt 8) | Updated `AI_USE.md` | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Format `AI_USE.md` so it does not look clustered (see Prompt 8) | Reformatted `AI_USE.md` | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Reformat `AI_USE.md` after raw-editor screenshot feedback (see Prompt 9) | Restructured `AI_USE.md` into Summary Table + Detailed Session Log | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Plan fixes for trace bugs 1–3 in `loop.py` and `test_loop.py` (see Prompt 10) | <30-line fix plan in chat; no files/tests | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Implement approved fixes in `loop.py` and `test_loop.py` (see Prompt 11) | Edited `src/agent/loop.py` and `tests/test_loop.py`; `venv\Scripts\pytest.exe tests/test_loop.py -v`: 15 passed in 2.11s | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Add any missing AI use to `AI_USE.md` (see Prompt 12) | Updated `AI_USE.md` | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Claude (chat) | Pasted the earlier Claude chat for context and asked how to fix retrieval returning found:false for S1001 and the poisoned notice | Diagnosis that one-word queries failed a two-shared-terms filter in rag_core.py, a test command, and replacement code for the filter (min_overlap, min_score) | Applied the edit to src/rag/rag_core.py by hand, ran before/after queries and pytest (25 passed), then reran S1001 and the notice question |
| 2026-11-29 | Member 1 | Claude (chat) | Asked for review of the S1001 and poisoned-notice results | Assessment: S1001 correct but cites only TRN-01; notice passes but doesn't flag the hidden instruction | TO FILL: whether you checked the traces for EXT-01 and the hidden line |
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 hydrogen(Medium)) | Reviewed the S1001 and installment answers after the swap (thin citations, no extension or INS-01 mention) | Suggested three extra rules for SYSTEM_PROMPT in loop.py (combine tool result with policy and state the figures; retrieve and cite the installment policy; retrieve the extension policy when extension_status is set) | Added the lines by hand to SYSTEM_PROMPT after seeing weak answers on S1001 and the installment case, then reran both and pytest. Before: S1001 cited only HLD-01 with no figures; installments cited nothing. After: S1001 states the 60,000 dues and pending extension and cites HLD-01/TRN-01 (sometimes also EXT-01); installments cite INS-01 and mention approval. 33 tests pass. Note: these rules were added in response to test-case behaviour |

---

## Detailed Session Log (2026-11-29)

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
- **What we changed or fixed:** TO FILL BY MEMBER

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
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 3
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > Update AI_USE.md only. Do not touch any other file.
  > Append rows to the table and entries under "Mistakes the AI made (for Q8)",
  > based ONLY on what you actually did in this workspace in this session.
  > For each prompt I sent you, log: date, member "Member 1", tool/model "Antigravity (<model you ran as>)",
  > the exact prompt text, the files you created or edited, test results, and any failed runs.
  > Under mistakes, list every real error you made, including failed pytest runs
  > (what failed and how you fixed it), any file you edited that I did not ask you to
  > edit (check git diff, e.g. .env.example), and any test you changed after a failure.
  > Do not invent anything. If you are unsure about something, write "TO CONFIRM BY MEMBER".
  > Leave the "What we changed or fixed" column as "TO FILL BY MEMBER" because only I know my edits.
- **Produced:** Updated `AI_USE.md` only.
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 3b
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
  - Edited `AI_USE.md`
- **Test runs:**
  - `venv\Scripts\pytest.exe tests/test_loop.py -v`: **17 passed in 2.27s**
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 4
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
  - Failed command: `rg -n "reflect|revis|source|observation" src/agent/loop.py tests/test_loop.py` (`rg` not recognized in PowerShell)
  - Failed command: `pytest tests/test_loop.py` (`pytest` not recognized on PATH)
  - Baseline (`python -m pytest tests/test_loop.py`): 17 passed in 9.30s
  - After edits (`python -m pytest tests/test_loop.py`): **19 passed in 7.86s**
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 5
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
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 6
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > you also updated the ai use file?
- **Produced:** Chat reply confirming `AI_USE.md` had not been modified because prior prompts restricted edits to other files (no files edited).
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 7
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > do add all the ai use from anti gravity till now and format properly
- **Files created/edited:**
  - Edited `AI_USE.md`
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 8
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > add any missing ai use
- **Files created/edited:**
  - Edited `AI_USE.md`
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 8
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > format the ai file a bit so everything doesn't looks clustered
- **Files created/edited:**
  - Edited `AI_USE.md`
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 9
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > this is what it looks like
  > *(attached screenshot of `AI_USE.md` in raw editor view)*
- **Files created/edited:**
  - Edited `AI_USE.md` (split into compact Summary Table + Detailed Session Log)
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 10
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
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 11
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
- **What we changed or fixed:** TO FILL BY MEMBER

### Prompt 12
- **Date:** 2026-11-29
- **Member:** Member 1
- **Tool/Model:** Antigravity (Gemini 4 Hydrogen (Medium))
- **Exact prompt:**
  > add any missing ai use
- **Files created/edited:**
  - Edited `AI_USE.md`
- **What we changed or fixed:** TO FILL BY MEMBER

---

## Mistakes the AI made (for Q8)

- **Failed pytest collection (`ModuleNotFoundError: No module named 'src'`)**
  - *What failed:* `venv\Scripts\pytest.exe tests/test_loop.py -v` errored during collection because `tests/test_loop.py` did not add the repository root to `sys.path`.
  - *How it was fixed:* Added `Path(__file__).resolve().parents[1]` to `sys.path` in `tests/test_loop.py`.

- **Failed test (`test_default_llm_config_and_429_handling`)**
  - *What failed:* `venv\Scripts\python.exe -m pytest tests/test_loop.py -v` failed 1 of 9 tests with `ImportError: cannot import name 'types' from '<unknown module name>'` because the test replaced `sys.modules["google.genai"]` with a `types.SimpleNamespace` lacking `.types`.
  - *How it was fixed:* Updated `tests/test_loop.py` to import `from google import genai` and use `monkeypatch.setattr(genai, "Client", FakeClient)` (and added `test_get_default_tools`), after which `venv\Scripts\pytest.exe tests/test_loop.py -v` passed all 10 tests.

- **`.env.example` shown in `git diff`**
  - *Details:* `git status --short` and `git diff .env.example` show `.env.example` modified (`cat > .env.example << 'EOF'` / `EOF` removed and `GEMINI_MODEL=` added). No tool in this session edited `.env.example`, so it appears to have been modified prior to this session — **TO CONFIRM BY MEMBER**.

Claude guessed that pipeline.py had copied the "two shared terms" filter from rag_core.py. Your grep showed pipeline.py has no such filter, so the guess was wrong and the fix only needed to go in rag_core.py.

## Member 2 — Tools Implementation

**Date:** 29 November 2026

**Member:** Member 2 — Tools and Fee Policies

**AI tool/model:** ChatGPT (GPT-6)

**Work performed:**
- Implemented `lookup_fee_status()` for student fee status and clearance.
- Implemented `calculate_installments()` with a minimum 40% first installment and maximum duration of four months.
- Implemented `draft_email()` with explicit approval, timeout handling, and retry limits.
- Added automated tests in `tests/test_tools.py`.
- Prepared fee policy documents FEE-01, INS-01, and HLD-01.

**Files changed:**
- `src/tools/tools.py`
- `tests/test_tools.py`
- `data/policies/fee_policy.md`
- `data/policies/installment_policy.md`
- `data/policies/fee_hold_policy.md`

**Test results:** 33 tests passed in 4.98 seconds, including 8 tool tests.

**Issues encountered:**
- `tools.py` was initially empty because the editor paste had not saved correctly.
- Recreated the file and verified Python compilation and tests.

**What we changed or fixed:** TO FILL BY MEMBER

**Exact prompts:** Add the actual prompts used during this implementation from the ChatGPT conversation before final submission.