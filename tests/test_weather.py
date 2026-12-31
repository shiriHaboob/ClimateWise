from unittest import TestCase
from climatewise.weather.scoring import resilience

class RiskTests(TestCase):
    def test_extremes(self):
        self.assertEqual(resilience([0, 1], risk=0), 50)
        self.assertEqual(resilience([0, 1], risk=1), 0)

    def test_fraction(self):
        self.assertAlmostEqual(resilience([0] + [1]*14, risk=1), 100/3)

    def test_empty(self):
        with self.assertRaises(ValueError):
            resilience([])
