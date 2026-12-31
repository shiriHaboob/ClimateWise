"""D checks the view with fixed inputs, independent of the ranking algorithm."""
from unittest import TestCase
from app.presenter import result_cards
from climatewise.contracts import Result


class PresenterTests(TestCase):
    def test_no_results(self):
        self.assertEqual(result_cards([]), [])

    def test_preserve_order_and_raw_values(self):
        rows = [Result("Z", 190, 61.235, ("H2", "H1"), "Rain"),
                Result("A", 160, 70, ("H3",), "Wind")]
        cards = result_cards(rows)
        self.assertEqual([r["listing_id"] for r in cards], ["Z", "A"])
        self.assertEqual(cards[0]["score"], 61.235)
        self.assertEqual(cards[1]["cost_usd"], 160)
        self.assertEqual(cards[0]["backups"], "H2, H1")
        cards[0]["explanation"] = "Edited for display"
        self.assertEqual(rows[0].explanation, "Rain")

    def test_empty_alternatives_have_an_explicit_label(self):
        card, = result_cards([Result("X", 160, 25, (), "No backup")])
        self.assertIn("USD 160.00", card["headline"])
        self.assertEqual(card["backups"], "None selected")
