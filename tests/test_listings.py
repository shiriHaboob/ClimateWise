from unittest import TestCase
from climatewise.service.example import example_query, examples
from climatewise.listings.filters import eligible
from climatewise.evaluation.metrics import retention

class ListingTests(TestCase):
    def test_boundary(self):
        self.assertEqual([s.key for s, _ in eligible(example_query(160), dict(examples()))], ["A"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            list(eligible(example_query(-1), []))

    def test_denominator(self):
        self.assertEqual(retention(1, 2), .5)
        with self.assertRaises(ValueError):
            retention(0, 0)
