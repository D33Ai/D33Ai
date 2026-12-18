import sqlite3
import unittest
from datetime import date
from unittest.mock import patch

import retrieval
from evaluate import CASES, compare
from fixtures import demo_database
from retrieval import Evidence, rank, retrieve, visible_clauses


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.db = demo_database()
        self.addCleanup(self.db.close)
        self.scope = dict(reader="sam", workspace="oak", asset="A", as_of=date(2026, 6, 1))

    def sources(self, **changes):
        rows = visible_clauses(self.db, **(self.scope | changes))
        return {row.source for row in rows}

    def test_same_asset_id_in_different_workspaces(self):
        self.assertEqual(self.sources(), {"O2", "O4", "O5"})
        self.assertEqual(self.sources(workspace="birch"), set())
        self.assertEqual(self.sources(reader="jo", workspace="birch"), {"X1", "X2"})

    def test_only_authorized_effective_rows_reach_the_ranker(self):
        with patch("retrieval.rank", wraps=rank) as spy:
            retrieve(self.db, **self.scope, question="security deposit", k=10)
        candidates = spy.call_args.args[1]
        self.assertEqual({hit.source for hit in candidates}, {"O2", "O4", "O5"})

    def test_role_on_second_asset_does_not_elevate_first(self):
        self.assertEqual(self.sources(asset="B"), {"B1"})
        self.assertNotIn("O8", self.sources())
        self.assertIn("O8", self.sources(reader="lee"))

    def test_revocation_applies_to_repeated_question(self):
        question = "Who pays for roof repairs?"
        self.assertTrue(retrieve(self.db, **self.scope, question=question))
        self.db.execute("DELETE FROM membership WHERE reader = ? AND asset = ?", ("sam", "A"))
        self.assertEqual(retrieve(self.db, **self.scope, question=question), [])
        self.assertEqual(self.sources(asset="B"), {"B1"})

    def test_hidden_amendment_never_restores_superseded_text(self):
        self.assertIn("O6", self.sources(as_of=date(2026, 4, 30)))
        self.assertFalse({"O6", "O7"} & self.sources(as_of=date(2026, 5, 1)))
        self.assertIn("O7", self.sources(reader="lee"))

    def test_effective_date_is_inclusive(self):
        self.assertIn("O1", self.sources(as_of=date(2026, 2, 28)))
        self.assertIn("O2", self.sources(as_of=date(2026, 3, 1)))
        self.assertIn("O3", self.sources(as_of=date(2027, 1, 1)))
        self.assertEqual(self.sources(as_of=date(2024, 12, 31)), set())

    def test_equal_date_conflict_is_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute(
                "INSERT INTO clauses VALUES (?, ?, ?, ?, ?, ?, ?)",
                ("O9", "oak", "A", "rent", "2025-01-01", "team", "Other terms."),
            )

    def test_citation_points_to_verbatim_evidence(self):
        hits = retrieve(self.db, **self.scope, question="Base rent increases?")
        self.assertEqual(hits, [Evidence("O4", "rent", "2025-01-01",
                                         "Base rent increases by 3% each January.")])

    def test_other_workspace_cannot_change_results_by_adding_matches(self):
        question = "When is written notice due to renew the lease?"
        before = retrieve(self.db, **self.scope, question=question)
        self.db.executemany(
            "INSERT INTO clauses VALUES (?, ?, ?, ?, ?, ?, ?)",
            [(f"noise{i}", "birch", "A", f"extra{i}", "2025-01-01", "team", question)
             for i in range(100)],
        )
        self.assertEqual(retrieve(self.db, **self.scope, question=question), before)
        self.assertEqual(before[0].source, "O2")

    def test_empty_input_and_stop_words(self):
        for question in ("", "what is the", "???"):
            self.assertEqual(retrieve(self.db, **self.scope, question=question), [])

    def test_invalid_limits_and_untyped_dates(self):
        for k in (0, 11, -1, True, 1.5):
            with self.assertRaises(ValueError):
                retrieve(self.db, **self.scope, question="rent", k=k)
        with self.assertRaises(TypeError):
            self.sources(as_of="2026-02-31")

    def test_tie_break_is_independent_of_insert_order(self):
        a = Evidence("a", "rent", "2025-01-01", "Rent")
        b = Evidence("b", "tax", "2025-01-01", "Rent tax")
        self.assertEqual(rank("rent", [b, a], 1), rank("rent", [a, b], 1))

    def test_expected_sources_and_known_paraphrase_miss(self):
        for case in CASES:
            with self.subTest(case=case.label):
                _, scoped = compare(self.db, case)
                if case.label == "paraphrase":
                    self.assertEqual(case.expected, "O2")
                    self.assertIsNone(scoped)
                else:
                    self.assertEqual(scoped, case.expected)

    def test_shortlist_depth_changes_recall(self):
        answerable = [c for c in CASES if c.expected is not None]
        hits = [sum(compare(self.db, c, k)[0] == c.expected for c in answerable)
                for k in range(1, 7)]
        self.assertEqual(hits, [4, 6, 7, 9, 9, 9])

    def test_negative_control_exposes_top_one_loss(self):
        case = next(c for c in CASES if c.label == "annual increase")
        self.assertEqual(compare(self.db, case), (None, "O4"))


if __name__ == "__main__":
    unittest.main()
