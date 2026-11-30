# University Help-Desk Agent

A grounded agent that answers student questions about fees, extensions,
transcripts, exams and hostel, using tools and a synthetic policy knowledge base.

Course: Agentic AI (7A), Air University Islamabad, Assignment 2 (Fall 2026)

## Team
1. Eeman Qamar (233097) — Member 1: Agent Loop (`src/agent/loop.py`), Reflection, Streamlit UI (`app.py`)
2. Abiha Irfan (230897) — Member 2: Tools (`src/tools/tools.py`) & Policies (`FEE-01`, `INS-01`, `HLD-01`)
3. Maha Amber (233106) — Member 3: RAG Pipeline (`src/rag/pipeline.py`, `src/rag/rag_core.py`) & Policies (`EXT-01`, `TRN-01`, `NOT-01`)

## Setup
```bash
python -m venv venv
source venv/Scripts/activate   # Windows Git Bash
pip install -r requirements.txt
cp .env.example .env           # then add your GEMINI_API_KEY and GEMINI_MODEL
```

## Run
```bash
# Run all automated tests (offline, no API calls)
python -m pytest tests -q

# Launch the Streamlit UI
streamlit run app.py

# Run the 10-case benchmark and Q6 chunking evaluation
python run_cases.py
python -m tests.run_retrieval_eval
```

## Structure
See folders: `src/agent`, `src/tools`, `src/rag`, `data`, `tests`, `traces`, `report`, `artifacts`.

## Data
All data is synthetic. No real personal data is used.

## AI use
See [AI_USE.md](AI_USE.md).
