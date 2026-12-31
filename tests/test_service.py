from unittest import TestCase
from climatewise.service.example import example_query, recommend_example

class JourneyTests(TestCase):
    def test_journey(self):
        results = recommend_example(example_query())
        self.assertEqual([r.listing_id for r in results], ["B", "A"])
        self.assertEqual([r.score for r in results], [100, 62.5])

    def test_feedback(self):
        results = recommend_example(example_query(backups=False))
        self.assertTrue(all(not r.alternatives for r in results))
        self.assertEqual(recommend_example(example_query(99)), [])
