# Loop Implementation Plan (`src/agent/loop.py`)

Design a self-contained ReAct loop in `src/agent/loop.py` matching `report/loop_design.md` and compatible with `src/agent/stubs.py`.

- **Entry point & DI**: `run_loop(user_query, llm=None, tools=None, trace_dir="traces")` accepts an injectable `llm(messages)` callable and `tools` dict for offline fake-LLM testing. `get_default_tools()` lazily imports `src/agent/stubs.py` and is called only when `tools is None`.
- **Default LLM (`GEMINI_MODEL`)**: Reads `GEMINI_MODEL` from `os.environ` (via `dotenv` if available), uses `google.genai` with `temperature=0` and `response_mime_type="application/json"`, and catches API errors (including 429) to return a safe failure JSON/message without crashing.
- **Prompt & JSON parsing**: Uses the Northfield University help-desk `SYSTEM_PROMPT` enforcing `{"thought", "action", "args"}` JSON output and untrusted `<observation>` rules. On malformed JSON, retries once with `"reply with valid JSON only"`, then fails safely.
- **Action validation & execution**: Only allows action names present as keys in the passed `tools` dict, plus `"ask_user"` and `"final_answer"` (no hard-coded tool names like `draft_email`). Unknown actions or tool exceptions become observation errors without crashing.
- **Step limit & repeated-action guard**: Enforces `MAX_STEPS = 6` for main loop steps (reflection LLM calls do not count toward `MAX_STEPS`). Tracks `(action, args)` signatures and stops early on duplicates or step exhaustion, answering from verified observations and stating unconfirmed gaps.
- **Observation wrapping**: `wrap_observation(source, payload)` neutralizes any `"</observation>"` (case-insensitive) inside the payload so retrieved text cannot close the tag, then wraps it as `<observation source="...">...</observation>`.
- **Reflection (max 1 check + 1 revision)**: Before returning `final_answer`, runs 4 deterministic code checks (fees/dates/percentages backed by a tool/source, non-empty `sources` for policy answers, no side-effect action executed without an approved status, and all cited `doc_id`s seen in observations) plus 1 model check (`PASS`/`FAIL` + reason). On `FAIL`, performs at most 1 revision attempt and re-checks; if still failing, returns the answer with a caution note.
- **Trace saving**: Writes Step N, Thought, Action, shortened Observation, Reflection, and Final answer + sources to `traces/`.

## Task List

1. Implement `get_default_tools()` (lazy import from `src/agent/stubs.py`) and `default_llm()` reading `GEMINI_MODEL`, with `temperature=0`, JSON response MIME type, and safe API/429 error handling.
2. Define `MAX_STEPS = 6` and `SYSTEM_PROMPT`.
3. Implement `wrap_observation(source, payload)` with `</observation>` neutralization and safe tool execution returning `{"ok": False, "error": ...}` on errors.
4. Implement `parse_step_json(raw_text, messages, llm)` with one `"reply with valid JSON only"` retry and safe fallback.
5. Implement action validation (`tools.keys() | {"ask_user", "final_answer"}`), `ask_user` exit, side-effect approval status tracking, and repeated `(action, args)` guard.
6. Implement `run_reflection(...)` (4 code checks + 1 model check, max 1 revision + caution fallback) excluded from `MAX_STEPS`.
7. Implement `run_loop(...)` orchestrating steps 1–6, step-limit fallback, and trace saving to `traces/`.
8. Create `tests/test_loop.py` with a scripted fake `llm` testing unknown action rejection, malformed JSON retry, step limit reached, repeated action stopped, `</observation>` neutralization, and invented citation failing reflection.
