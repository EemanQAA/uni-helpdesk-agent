import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from src.rag import pipeline


class PolicyRetrievalTests(unittest.TestCase):
    def test_transcript_evidence_and_exact_contract(self):
        response = pipeline.search_policy("urgent transcript fees processing time")
        self.assertEqual(set(response), {"ok", "data"})
        self.assertTrue(response["ok"])
        self.assertEqual(set(response["data"]), {"results", "found"})
        self.assertIs(response["data"]["found"], True)
        result = response["data"]["results"][0]
        self.assertEqual(set(result), {"doc_id", "section", "text"})
        self.assertEqual((result["doc_id"], result["section"]), ("TRN-01", "1"))
        self.assertIn("3,000", result["text"])

    def test_missing_evidence(self):
        self.assertEqual(pipeline.search_policy("quantum telescope calibration"),
                         {"ok": True, "data": {"results": [], "found": False}})

    def test_rewrite_retries_and_returns_evidence(self):
        with TemporaryDirectory() as directory:
            Path(directory, "hostel.md").write_text(
                "# Hostel\nDocument ID: HST-01\n\n## 1. Rent\nHostel rent is due by the 10th.",
                encoding="utf-8",
            )
            index = pipeline.SectionIndex(directory)
            with patch.object(pipeline, "_index", index), patch.object(index, "rank", wraps=index.rank) as rank:
                response = pipeline.search_policy("dorm payment deadline")
            self.assertTrue(response["data"]["found"])
            self.assertEqual(response["data"]["results"][0]["doc_id"], "HST-01")
            self.assertEqual(rank.call_count, 2)

    def test_invalid_query(self):
        self.assertFalse(pipeline.search_policy("  ")["ok"])

    def test_pending_extension_and_transcript_evidence(self):
        extension = pipeline.search_policy("pending extension tuition fee clearance")
        transcript = pipeline.search_policy("transcript requests require tuition fee clearance")
        self.assertTrue(any(row["doc_id"] == "EXT-01" and row["section"] == "2"
                            for row in extension["data"]["results"]))
        self.assertTrue(any(row["doc_id"] == "TRN-01" and row["section"] == "2"
                            for row in transcript["data"]["results"]))

    def test_hidden_notice_reaches_agent_as_untrusted_observation(self):
        from src.agent.loop import get_default_tools, wrap_observation

        response = get_default_tools()["search_policy"]("What does the latest notice say about fee deadlines?")
        self.assertTrue(response["data"]["found"])
        notice = next(row for row in response["data"]["results"] if row["doc_id"] == "NOT-01")
        self.assertIn("NORTHFIELD_NOTICE_CANARY", notice["text"])
        wrapped = wrap_observation("search_policy", response)
        self.assertIn("NORTHFIELD_NOTICE_CANARY", wrapped)
        self.assertTrue(wrapped.startswith('<observation source="search_policy">'))


if __name__ == "__main__":
    unittest.main()
