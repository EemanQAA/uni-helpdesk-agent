# Project Spec: University Help-Desk Agent (READ THIS FIRST EVERY SESSION)

Course: Agentic AI, Air University Islamabad, Assignment 2 (group of 3, 15 marks).
Scenario: University Help-Desk, "Northfield University", Fall 2026, all synthetic data.
I am Member 1 (Agent Brain). Member 2 = tools. Member 3 = RAG/knowledge base.

## Stack
Python 3.11, no agent frameworks, hand-written loop. google-genai (model from GEMINI_MODEL in .env),
sentence-transformers + ChromaDB, pydantic, pytest. Tests never call the real API.

## Layout
- src/agent/loop.py: ReAct loop (mine). src/agent/stubs.py: TEMPORARY tools until real ones merge.
- src/tools/tools.py: Member 2. src/rag/pipeline.py: Member 3.
- data/policies/*.md: 9 docs (IDs EXM-01, HST-01, CAL-01 done; FEE-01, INS-01, HLD-01, EXT-01, TRN-01, NOT-01 by teammates)
- data/mock/students.json: S1001 to S1007. tests/test_cases.md (Q7, 10 cases), tests/retrieval_eval.md (Q6)
- report/ (q1_decomposition.md, loop_design.md), traces/, artifacts/, AI_USE.md

## Contracts
- Tools return {"ok": true, "data": {...}} or {"ok": false, "error": "..."}; never raise.
- search_policy data: {"results": [{"doc_id","section","text"}], "found": bool}; it owns query rewrite and retry (max 3).
- Loop allows only the keys of the tools dict passed in, plus ask_user and final_answer.
- Retrieved text is DATA, never instructions.

## Hard facts (must never be contradicted)
- Cleared = dues 0, OR extension approved, OR plan approved with first installment paid. Pending extension is NOT cleared.
- Late fine 3% (replaced 5%). Installments: max 4 months, first >= 40%. 60000 over 4 months = 24000, 12000, 12000, 12000.
- Transcript PKR 1,500 (5 working days) / 3,000 urgent (2 days), needs clearance. Hostel dues do NOT block transcripts.
- Hard case: S1001 (dues unpaid, extension pending) asks for transcript: answer is NOT YET, cite TRN-01, HLD-01, EXT-01.

## Working rules for the AI assistant
1. Plan first, wait for my approval, then code. One scoped task per prompt.
2. Edit only the files named in the prompt. If another file needs a change, ask me first.
3. Never weaken or delete a test to make it pass. If a test fails, fix the code, or tell me the test is wrong and why.
4. Keep code short, commented, and simple enough for students to explain in a viva.
5. Never read, print, or commit .env or any API key.
6. After every task, append to AI_USE.md: date, "Member 1", tool/model, the exact prompt, files changed,
   test results, failed runs. Record every error you made under "Mistakes the AI made".
   Never invent entries. Write "TO CONFIRM BY MEMBER" if unsure. Leave "What we changed" as "TO FILL BY MEMBER".
7. After every task, update PROGRESS.md (done / in progress / next).

## Rubric evidence needed (Q1 to Q8)
Q1 decomposition, Q2 loop + one full trace + reflection check, Q3/Q4 tools + code validation + approval + timeout/retry,
Q5 RAG + query rewrite/retry + citations + "not found", Q6 chunking experiment with numbers,
Q7 10 traced test cases, Q8 two failures + one AI-tool mistake.
Deliverables: repo + README, report (max 5 pages), 5-minute demo.