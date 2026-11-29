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
| 2026-11-29 | Member 1 | Antigravity (Gemini 4 Hydrogen (Medium)) | Read PROJECT_SPEC.md. Edit only src/agent/loop.py and tests/test_loop.py. Do not run the full suite. Do NOT plan separately, implement directly, and keep your reply to changed functions + test result. Bug: with input "I am S1001. Can I get my transcript?" the model skipped lookup_fee_status and answered wrongly. Fix in code: 1. Required-tool guard: if the user message matches S\d{4} and "lookup_fee_status" is a key in tools but has not been called this run, block final_answer and ask_user, add a wrapped observation telling the model to call lookup_fee_status first, and continue. Allow this nudge only once per run; after that stop with status "error" and a clear message. The nudge does not count as a repeated action. 2. In the model reflection call, include a short summary of the tool observations so it can detect contradictions. Add 2 tests with the fake llm: (a) final_answer is blocked until lookup_fee_status was called, (b) a second refusal ends safely. Never weaken existing tests. Append one row to AI_USE.md (exact prompt, files changed, test result, TO FILL BY MEMBER). Skip PROGRESS.md. | Edited `src/agent/loop.py` and `tests/test_loop.py`; `venv\Scripts\pytest.exe tests/test_loop.py -v`: 17 passed in 2.27s | TO FILL BY MEMBER |
| 2026-11-29 | Member 1 | Claude (chat) | Asked to review Member 3's RAG zip and the required-tool bug | Review, a section-based search_policy adapter (pipeline.py), a fix design for the guard | Tested the adapter before sharing; [TO FILL: what you changed] |
| 2026-11-29 | Member 3 (Maha) | ChatGPT/Codex; Claude (teammate, relayed feedback) | Supplied the Fall 2026 facts and assignment, then asked for the Member 3 RAG role. Relayed Claude feedback to disclose AI use, add TRN-01 / EXT-01 / NOT-01, adapt the shared Markdown pipeline, and run the real ten-question benchmark and tests. Follow-up asked to keep the hidden notice retrievable and push a PR. Claude's original input was not supplied. | TF-IDF starter and benchmark; Markdown policies, pipeline integration, retrieval tests and benchmark on the shared checkout. Claude supplied the relayed integration feedback. | Ran the original benchmark and rewrite on Windows. Updated the integration to retain the hidden Q7 test instruction inside untrusted tool evidence. Shared checkout lacks two expected policy files. Antigravity was not run for this contribution. |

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

---

## Mistakes the AI made (for Q8)

- **Failed pytest collection (`ModuleNotFoundError: No module named 'src'`)**
  - *What failed:* `venv\Scripts\pytest.exe tests/test_loop.py -v` errored during collection because `tests/test_loop.py` did not add the repository root to `sys.path`.
  - *How it was fixed:* Added `Path(__file__).resolve().parents[1]` to `sys.path` in `tests/test_loop.py`.

- **Failed test (`test_default_llm_config_and_429_handling`)**
  - *What failed:* `venv\Scripts\python.exe -m pytest tests/test_loop.py -v` failed 1 of 9 tests with `ImportError: cannot import name 'types' from '<unknown module name>'` because the test replaced `sys.modules["google.genai"]` with a `types.SimpleNamespace` lacking `.types`.
  - *How it was fixed:* Updated `tests/test_loop.py` to import `from google import genai` and use `monkeypatch.setattr(genai, "Client", FakeClient)` (and added `test_get_default_tools`), after which `venv\Scripts\pytest.exe tests/test_loop.py -v` passed all 10 tests.

- **`.env.example` shown in `git diff`**
  - *Details:* `git status --short` and `git diff .env.example` show `.env.example` modified (`cat > .env.example << 'EOF'` / `EOF` removed and `GEMINI_MODEL=` added). No tool in this session edited `.env.example`, so it appears to have been modified prior to this session ΓÇö **TO CONFIRM BY MEMBER**.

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

