"""Cross-module regressions on artificial examples. Add real adapters as you build."""
from datetime import date
from dataclasses import replace
from unittest import TestCase
from climatewise.activities.planner import plan_trip, replay
from climatewise.service.example import examples, example_query, recommend_example
from climatewise.evaluation.metrics import retention
from climatewise.weather.scoring import resilience
from climatewise.weather.windows import valid_dates

class IntegrationTests(TestCase):
    def test_exact_budget_does_not_leak_into_next_query(self):
        base = example_query()
        first = recommend_example(base)
        exact = recommend_example(replace(base, budget_usd=160))
        self.assertEqual([(r.listing_id, r.cost_usd) for r in exact], [("A", 160)])
        self.assertEqual(first, recommend_example(base))

    def test_not_allowed_means_no_substitution(self):
        q = example_query(backups=False)
        for _, places in examples():
            self.assertEqual(replay(q, plan_trip(q, places), places, (8, 9)), (0, ()))

    def test_missed_requests_remain_in_quality_denominator(self):
        q = replace(example_query(), requests=(("nature",), ("unknown",)))
        _, places = next(examples())
        plan = plan_trip(q, places)
        kept, used = replay(q, plan, places, (5, 6))
        self.assertEqual((len(plan), kept, len(used)), (2, 1, 1))
        self.assertEqual(retention(kept, len(plan)), 0.5)

    def test_expected_score_after_two_disruptions(self):
        q = example_query()
        _, places = next(examples())
        plan = plan_trip(q, places)
        utility = [retention(replay(q, plan, places, path)[0], 2)
                   for path in [(0, 0)] * 9 + [(5, 6)]]
        self.assertAlmostEqual(resilience(utility, risk=0.5), 72.5)
        self.assertEqual(resilience(utility, risk=1), 50)

    def test_gap_or_duplicate_is_rejected(self):
        d = date(2021, 3, 1)
        for other in [d, date(2021, 3, 3)]:
            self.assertFalse(valid_dates([d, other], 2, "development"))
        self.assertTrue(valid_dates([d, date(2021, 3, 2)], 2, "development"))

    def test_no_cross_split_window(self):
        self.assertFalse(valid_dates([date(2021, 12, 31), date(2022, 1, 1)], 2, "development"))
        self.assertFalse(valid_dates([date(2022, 12, 31), date(2023, 1, 1)], 2, "validation"))
        self.assertTrue(valid_dates([date(2023, 12, 31), date(2024, 1, 1)], 2, "test"))
