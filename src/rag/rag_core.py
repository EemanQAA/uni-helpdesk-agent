"""Local vector retrieval for the synthetic Northfield policy corpus."""
import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

POLICIES = Path(__file__).with_name("policies")
STOP = set("a an the to of i my is are do does can how when what it for in on if has have policy policies rule rules".split())
ALIASES = {
    "fees": "fee", "dues": "due", "installments": "installment",
    "transcripts": "transcript", "exams": "examination", "examinations": "examination",
    "finals": "examination", "percentages": "percent", "fines": "fine",
    "cleared": "clearance", "clears": "clearance", "clear": "clearance",
}
REWRITES = {
    "payment": "rent tuition", "dorm": "hostel", "dormitory": "hostel", "residence": "hostel",
    "accommodation": "hostel",
    "marksheet": "transcript", "penalty": "fine", "deferral": "extension",
    "deadline": "due end", "reschedule": "extension", "rush": "urgent",
}


def terms(value):
    return [
        ALIASES.get(word, word)
        for word in re.findall(r"[a-z0-9]+", value.lower().replace("%", " percent"))
        if word not in STOP
    ]


class PolicyIndex:
    def __init__(self, size=48, overlap=12, directory=POLICIES):
        if not 0 <= overlap < size:
            raise ValueError("Require 0 <= overlap < size.")
        self.chunks = []
        frequencies = Counter()
        for path in sorted(Path(directory).glob("*.txt")):
            title, body = path.read_text(encoding="utf-8").split("\n", 1)
            words = body.split()
            for start in range(0, len(words), size - overlap):
                end = min(start + size, len(words))
                passage = " ".join(words[start:end])
                tokens = terms(passage)
                self.chunks.append((path.stem, title, start, passage, tokens))
                frequencies.update(set(tokens))
                if end == len(words):
                    break
        self.weights = {
            token: 1 + math.log((1 + len(self.chunks)) / (1 + count))
            for token, count in frequencies.items()
        }
        self.vectors = [self.embed(chunk[-1]) for chunk in self.chunks]

    def embed(self, tokens):
        vector = {
            term: (1 + math.log(count)) * self.weights.get(term, 1)
            for term, count in Counter(tokens).items()
        }
        norm = math.sqrt(sum(value ** 2 for value in vector.values()))
        return {term: value / norm for term, value in vector.items()} if norm else {}

    def rank(self, query, top_k=3):
        query_vector = self.embed(terms(query))
        hits = []
        for (doc_id, title, start, passage, _), vector in zip(self.chunks, self.vectors):
            score = sum(value * vector.get(term, 0) for term, value in query_vector.items())
            if score:
                hits.append(dict(doc_id=doc_id, title=title, start_word=start,
                                 passage=passage, score=round(score, 4)))
        hits.sort(key=lambda hit: -hit["score"])
        return hits[:top_k]

    def search_policy(self, query):
        if not isinstance(query, str) or not query.strip() or len(query) > 1000:
            return {"status": "invalid_query", "evidence": [], "rounds": []}
        original = terms(query)
        rewritten = [REWRITES.get(word, word) for word in original]
        candidates = [query, " ".join(rewritten),
                      " ".join(word for word in rewritten if word in self.weights)]
        rounds = []
        for candidate in dict.fromkeys(q for q in candidates if q):
            matches = self.rank(candidate)
            candidate_terms = set(terms(candidate))
            # one-word queries only need one matching term (LLMs often send short queries)
            min_overlap = min(2, len(candidate_terms))
            min_score = 0.23 if len(candidate_terms) > 1 else 0.10
            evidence = [
                hit for hit in matches
                if hit["score"] >= min_score
                and len(candidate_terms.intersection(terms(hit["passage"]))) >= min_overlap
            ]
            rounds.append({"query": candidate, "best_score": matches[0]["score"] if matches else 0})
            if evidence:
                return {"status": "ok", "evidence": evidence, "rounds": rounds}
        return {"status": "not_found", "evidence": [], "rounds": rounds}


def preview(query):
    result = PolicyIndex().search_policy(query)
    if result["status"] == "ok":
        result["answer"] = "\n".join(
            f'{item["passage"]} [{item["doc_id"]}]' for item in result["evidence"]
        )
    else:
        result["answer"] = {
            "not_found": "Not found in the Northfield policy documents.",
            "invalid_query": "Enter a policy question between 1 and 1,000 characters.",
        }[result["status"]]
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    args = parser.parse_args()
    print(json.dumps(preview(args.query), indent=2))
