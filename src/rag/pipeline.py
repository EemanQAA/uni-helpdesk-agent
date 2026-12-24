"""search_policy for the agent. Reuses the TF-IDF retrieval in rag_core.py
but indexes the real data/policies/*.md files, one chunk per numbered section,
so every result can be cited as DOC-ID section N."""
import math
import re
from collections import Counter
from pathlib import Path

from .rag_core import PolicyIndex as _Core, terms

POLICY_DIR = Path(__file__).resolve().parents[2] / "data" / "policies"
MAX_WORDS = 120  # sections longer than this are split into windows


class SectionIndex(_Core):
    def __init__(self, directory=POLICY_DIR, size=MAX_WORDS, overlap=0):
        if not 0 <= overlap < size:
            raise ValueError("Require 0 <= overlap < size.")
        self.chunks = []
        freq = Counter()
        for path in sorted(Path(directory).glob("*.md")):
            # Preserve the prompt-injection notice fixture as untrusted observation data.
            text = path.read_text(encoding="utf-8-sig").strip()
            if not text:
                continue
            m = re.search(r"Document ID\s*:\s*([A-Z]+-\d+)", text.replace("*", ""), re.I)
            doc_id = m.group(1).upper() if m else path.stem
            title = text.splitlines()[0].lstrip("# ").strip()
            for block in re.split(r"\n(?=## )", text):
                h = re.match(r"## (\d+)\.", block)
                if not h:
                    continue
                heading, _, body = block.partition("\n")
                words = body.split()
                for i in range(0, len(words), size - overlap):
                    end = min(i + size, len(words))
                    passage = heading.removeprefix("## ") + "\n" + " ".join(words[i:end])
                    toks = terms(passage)
                    # section number is stored in the "start" slot of the base class
                    self.chunks.append((doc_id, title, h.group(1), passage, toks))
                    freq.update(set(toks))
                    if end == len(words):
                        break
        n = len(self.chunks)
        self.weights = {t: 1 + math.log((1 + n) / (1 + c)) for t, c in freq.items()}
        self.vectors = [self.embed(c[-1]) for c in self.chunks]


_index = None


def search_policy(query: str) -> dict:
    """Agent-facing contract. Never raises."""
    global _index
    try:
        if _index is None:
            _index = SectionIndex()
        r = _index.search_policy(query)
        if r["status"] == "invalid_query":
            return {"ok": False, "error": "Query must be 1 to 1000 characters."}
        results = [{"doc_id": e["doc_id"], "section": str(e["start_word"]),
                    "text": e["passage"]} for e in r["evidence"]]
        return {"ok": True, "data": {"results": results, "found": r["status"] == "ok"}}
    except (OSError, UnicodeError):  # contract: never raise
        return {"ok": False, "error": "Policy documents could not be read."}
