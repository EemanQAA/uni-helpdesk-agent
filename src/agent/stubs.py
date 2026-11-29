"""TEMPORARY stubs so the loop can be tested before the real tools/RAG are merged.
Replace with Member 2's tools and Member 3's search_policy later."""
import json, re, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def lookup_fee_status(student_id: str) -> dict:
    if not re.fullmatch(r"S\d{4}", str(student_id)):
        return {"ok": False, "error": "Invalid student ID. Expected S plus 4 digits."}
    with open(ROOT / "data/mock/students.json", encoding="utf-8") as f:
        students = json.load(f)["students"]
    for s in students:
        if s["student_id"] == student_id:
            plan = s["installment_plan"]
            cleared = (
                s["tuition_dues"] == 0
                or s["extension_status"] == "approved"
                or bool(plan and plan["status"] == "approved" and plan["first_installment_paid"])
            )
            return {"ok": True, "data": {
                "student_id": student_id,
                "tuition_dues": s["tuition_dues"],
                "extension_status": s["extension_status"],
                "installment_plan": plan,
                "hostel_dues": s["hostel_dues"],
                "cleared": cleared,
            }}
    return {"ok": False, "error": "Student not found."}


def calculate_installments(amount, months) -> dict:
    if not isinstance(amount, (int, float)) or amount <= 0:
        return {"ok": False, "error": "amount must be a positive number."}
    if not isinstance(months, int) or not 1 <= months <= 4:
        return {"ok": False, "error": "months must be an integer from 1 to 4."}
    if months == 1:
        return {"ok": True, "data": {"schedule": [amount]}}
    first = math.ceil(amount * 0.4)
    rest = (amount - first) / (months - 1)
    return {"ok": True, "data": {"schedule": [first] + [round(rest)] * (months - 1)}}


def search_policy(query: str) -> dict:
    words = {w for w in re.findall(r"[a-z0-9]+", query.lower()) if len(w) > 2}
    scored = []
    for path in (ROOT / "data/policies").glob("*.md"):
        text = path.read_text(encoding="utf-8")
        m = re.search(r"Document ID:\s*([A-Z]+-\d+)", text)
        doc_id = m.group(1) if m else path.stem
        for block in re.split(r"\n(?=## )", text):
            h = re.match(r"## (\d+)\.", block)
            if not h:
                continue
            score = sum(1 for w in words if w in block.lower())
            if score:
                scored.append((score, {"doc_id": doc_id, "section": h.group(1), "text": block.strip()}))
    scored.sort(key=lambda x: -x[0])
    top = scored[:3]
    return {"ok": True, "data": {"results": [r for _, r in top],
                                 "found": bool(top) and top[0][0] >= 2}}