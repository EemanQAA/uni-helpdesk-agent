# University Help-Desk Agent

A grounded AI agent that answers student questions about fees, extensions, transcripts, exams and the hostel for a fictional university (Northfield University). It uses real tools and a policy knowledge base, cites the policy section behind every answer, and refuses questions outside its scope.

## Features

- **Hand-written ReAct loop** (`src/agent/loop.py`): the model reasons, calls a tool, reads the result and repeats, with a 6-step limit, a repeated-action guard and safe handling of malformed replies. No agent framework is used.
- **Self-check (reflection):** before answering, the agent checks its draft against the tool results and policy rules, and revises it once if the check fails.
- **Tools** (`src/tools/tools.py`): `lookup_fee_status`, `calculate_installments` and `draft_email`, which only sends after explicit approval.
- **Policy retrieval (RAG)** (`src/rag/`): searches the policy documents in `data/policies/` section by section, so every answer can cite a source such as `TRN-01 section 2`.
- **Prompt-injection safety:** retrieved text is wrapped as untrusted data and is never followed as an instruction.
- **Streamlit UI** (`app.py`) showing the answer, its sources and the full reasoning trace.

## Setup

```bash
python -m venv venv
source venv/Scripts/activate   # Windows Git Bash (on macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
cp .env.example .env           # then add your GEMINI_API_KEY and GEMINI_MODEL
```

## Run

```bash
streamlit run app.py                 # web UI
python -m pytest tests -q            # automated tests (offline, no API calls)
python run_cases.py                  # 10-case benchmark
python -m tests.run_retrieval_eval   # retrieval evaluation
```

## Project structure

| Folder | Contents |
|---|---|
| `src/agent` | ReAct loop, reflection and system prompt |
| `src/tools` | Fee, installment and email tools |
| `src/rag` | Policy indexing and search |
| `data/policies` | Synthetic university policy documents |
| `data/mock` | Synthetic student records |
| `tests` | Unit tests, benchmark cases and retrieval evaluation |
| `traces` | Example reasoning traces; new runs also write their traces here |

## Example traces

- [Transcript request with a fee check](traces/example_transcript_fee_check.txt)
- [Installment plan calculation](traces/example_installment_plan.txt)
- [Out-of-scope question, politely refused](traces/example_out_of_scope.txt)

## Data

All data is synthetic. No real personal data is used.
