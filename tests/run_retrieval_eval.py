"""Rank the ten retrieval-evaluation questions using the checked-in policy corpus."""
from pathlib import Path
import re

from src.rag.pipeline import POLICY_DIR, SectionIndex

SETTINGS = [(12, 0), (12, 6), (48, 12), (120, 0)]
EVAL_FILE = Path(__file__).with_name("retrieval_eval.md")
# The shared question table specifies documents. These are the numbered clauses
# containing the expected answers in the current checkout.
CLAUSES = {
    1: {("EXM-01", "1")}, 2: {("EXM-01", "2")}, 3: {("HST-01", "1")},
    4: {("HST-01", "4")}, 5: {("CAL-01", "1"), ("CAL-01", "2")},
    8: {("TRN-01", "1")}, 9: {("EXT-01", "2"), ("HLD-01", "3")}, 10: {("EXM-01", "5")},
        6: {("FEE-01", "3")}, 7: {("INS-01", "2")},
}


def main():
    questions = []
    for line in EVAL_FILE.read_text(encoding="utf-8").splitlines():
        fields = [field.strip() for field in line.strip("|").split("|")]
        if len(fields) >= 4 and fields[0].isdigit():
            questions.append((int(fields[0]), fields[1], set(re.findall(r"[A-Z]+-\d+", fields[3]))))
    assert len(questions) == 10
    print("| Chunk words | Overlap | Chunks | Hit@3 (all 10) | Hit@3 (sources available) | MRR@3 (all 10) |")
    print("|---:|---:|---:|---:|---:|---:|")
    for size, overlap in SETTINGS:
        index = SectionIndex(POLICY_DIR, size, overlap)
        documents = {chunk[0] for chunk in index.chunks}
        ranks = []
        available = 0
        for number, query, sources in questions:
            available += bool(sources & documents)
            matches = index.rank(query, top_k=3)
            targets = CLAUSES.get(number)
            ranks.append(next((i for i, row in enumerate(matches, 1)
                               if row["doc_id"] in sources and
                               (targets is None or (row["doc_id"], row["start_word"]) in targets)), 0))
        hits = sum(bool(rank) for rank in ranks)
        mrr = sum(1 / rank for rank in ranks if rank) / len(questions)
        print(f"| {size} | {overlap} | {len(index.chunks)} | {hits}/10 | {hits}/{available} | {mrr:.3f} |")
    print("\nMissing expected documents:", ", ".join(sorted(set.union(*(sources for _, _, sources in questions)) - documents)))


if __name__ == "__main__":
    main()
