"""C tests the engine through its public API without any UI dependencies."""
from dataclasses import replace
from unittest import TestCase
from climatewise.demo import example_query
from climatewise.engine import recommend


class EngineTests(TestCase):
    def test_other_destination_excludes_the_fixture(self):
        self.assertEqual(recommend(replace(example_query(), destination="Elsewhere")), [])

    def test_limit_is_applied_after_ranking(self):
        self.assertEqual([r.listing_id for r in recommend(example_query(), limit=1)], ["B"])
        for bad in (0, -1, 0.5, True):
            with self.assertRaises(ValueError):
                recommend(example_query(), limit=bad)

    def test_score_ties_prefer_lower_cost(self):
        rows = recommend(example_query(240))
        self.assertEqual([r.listing_id for r in rows], ["B", "C", "A"])
        self.assertEqual(rows[0].score, rows[1].score)
        self.assertLess(rows[0].cost_usd, rows[1].cost_usd)

    def test_new_request_recomputes_without_mutating_first(self):
        first = recommend(example_query())
        rejected = recommend(example_query(backups=False))
        self.assertEqual([r.listing_id for r in rejected], ["A", "B"])
        self.assertEqual([len(r.alternatives) for r in first], [2, 1])
        self.assertEqual(first, recommend(example_query()))
