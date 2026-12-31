from unittest import TestCase
from climatewise.activities.planner import plan_trip, replay
from climatewise.service.example import example_query, examples

class ActivityTests(TestCase):
    def test_daily_no_reuse_and_reset(self):
        query = example_query()
        for (_, places), expected in zip(examples(), (1, 2)):
            plan = plan_trip(query, places)
            self.assertEqual(replay(query, plan, places, (0, 0))[0], 2)
            for _ in range(2):
                count, used = replay(query, plan, places, (4, 4))
                self.assertEqual(count, expected)
                self.assertEqual(len(set(used)), expected)

    def test_misses_stay(self):
        self.assertEqual(len(plan_trip(example_query(), [])), 2)
