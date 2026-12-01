import csv
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "pipeline"))

from deduplicate_records import deduplicate, load_records


def read(name):
    with open(DATA / name, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


class Consistency(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = read("records_deduplicated.csv")
        cls.log = read("screening_log.csv")
        cls.kept = {r["record_id"] for r in cls.records if not r["duplicate_of"]}

    def decided(self, decision):
        return {r["record_id"] for r in self.log if r["decision"] == decision}

    def test_identification_and_duplicates(self):
        self.assertEqual(len(self.records), 1920)
        self.assertEqual(Counter(r["match_rule"] for r in self.records)["DOI"], 524)
        self.assertEqual(len(self.kept), 1396)
        self.assertTrue(all(r["duplicate_of"] in self.kept for r in self.records if r["duplicate_of"]))

    def test_deduplication_reruns_identically(self):
        rerun = {r["record_id"]: (r["duplicate_of"], r["match_rule"]) for r in deduplicate(load_records())}
        stored = {r["record_id"]: (r["duplicate_of"], r["match_rule"]) for r in self.records}
        self.assertEqual(rerun, stored)

    def test_screening_flow(self):
        self.assertEqual({r["record_id"] for r in self.log}, self.kept)
        self.assertEqual(Counter(r["stage"] for r in self.log)["Full text"], 99)
        decisions = Counter(r["decision"] for r in self.log)
        self.assertEqual((decisions["Included"], decisions["Contextual evidence"], decisions["Retracted"]), (30, 15, 8))
        self.assertEqual(sum(r["criterion"] == "Not recorded" for r in self.log), 827)

    def test_matrices_match_corpus(self):
        corpus = {r["record_id"] for r in read("corpus_v41.csv")}
        for name in ("extraction_master.csv", "fulltext_coding.csv"):
            self.assertEqual({r["record_id"] for r in read(name)}, corpus, name)

    def test_corpus_v41_is_v36_corpus_plus_new_eligible(self):
        eligible = {r["record_id"] for r in read("fulltext_new_candidates.csv") if r["ft_status"] == "Eligible"}
        corpus = {r["record_id"] for r in read("corpus_v41.csv")}
        self.assertEqual(corpus, self.decided("Included") | eligible)
        self.assertEqual(len(corpus), 88)

    def test_retractions_match_log(self):
        retracted = {r["record_id"] for r in self.log if r["decision_v41"] == "Retracted"}
        self.assertEqual({r["record_id"] for r in read("retractions.csv")}, retracted)
        self.assertTrue(self.decided("Retracted") <= retracted)

    def test_n10_reassessment_matches_log(self):
        decisions = {r["record_id"]: r["decision"] for r in self.log}
        for row in read("n10_reassessment.csv"):
            self.assertEqual(decisions[row["record_id"]], row["decision_v36_v4"])

    def test_rescreening_matrix_covers_unrecorded(self):
        unrecorded = {r["record_id"] for r in self.log if r["criterion"] == "Not recorded"}
        self.assertEqual({r["record_id"] for r in read("rescreening_827.csv")}, unrecorded)

    def test_fulltext_audit_matches_full_text_stage(self):
        audit = {r["record_id"]: r["decision"] for r in read("fulltext_audit.csv")}
        stage = {r["record_id"]: r["decision"] for r in self.log if r["stage"] == "Full text"}
        self.assertEqual(audit, stage)

    def test_sjr_contextual_coding_matches_log(self):
        moved = {r["record_id"] for r in self.log if r["decision"] == "Contextual evidence" and r["criterion"] == "CI(3)"}
        self.assertEqual({r["record_id"] for r in read("sjr_contextual_coding.csv")}, moved)

    def test_study_validity_coding_matches_corpus(self):
        self.assertEqual({r["record_id"] for r in read("study_validity_coding.csv")}, {r["record_id"] for r in read("corpus_v41.csv")})

    def test_new_search_sets_are_new_and_unique(self):
        known = {r["source_id"] for r in self.records if r["database"] == "Scopus"}
        update, non_oa = read("update_search_candidates.csv"), read("sensitivity_non_oa.csv")
        eids = [r["eid"] for r in update + non_oa]
        self.assertEqual(len(eids), len(set(eids)))
        self.assertFalse(set(eids) & known)
        self.assertTrue(all(r["open_access"] == "No" for r in non_oa))

    def test_codebook_covers_every_column(self):
        documented = {(r["file"], r["variable"]) for r in read("codebook.csv")}
        for name in {f for f, _ in documented}:
            for column in read(name)[0]:
                self.assertIn((name, column), documented, f"{name}:{column}")

    def test_ai_prescreening_covers_every_record(self):
        screened = {(r["set"], r["record_id"]) for r in read("ai_prescreening.csv")}
        expected = {("rescreening_827", r["record_id"]) for r in read("rescreening_827.csv")}
        expected |= {("update_search_candidates", r["record_id"]) for r in read("update_search_candidates.csv")}
        expected |= {("sensitivity_non_oa", r["record_id"]) for r in read("sensitivity_non_oa.csv")}
        self.assertEqual(screened, expected)

    def test_fulltext_candidates_match_prescreening(self):
        forwarded = {r["record_id"] for r in read("ai_prescreening.csv")
                     if r["set"] != "sensitivity_non_oa" and r["ai_decision"] in ("Include", "Unsure")}
        rows = read("fulltext_new_candidates.csv")
        self.assertEqual({r["record_id"] for r in rows}, forwarded)
        self.assertTrue({r["ft_status"] for r in rows} <= {"Eligible", "Excluded", "Retracted", "Not verified"})

    def test_extraction_update_matches_eligible(self):
        eligible = {r["record_id"] for r in read("fulltext_new_candidates.csv") if r["ft_status"] == "Eligible"}
        self.assertEqual({r["record_id"] for r in read("extraction_update.csv")}, eligible)


if __name__ == "__main__":
    unittest.main()
