"""Tests for the pure CArsi calculator logic (no SDK required)."""
import unittest

from carsi_calc import compute_totals, format_markdown, parse_input


class ParseInputTest(unittest.TestCase):
    def test_single_line(self):
        items = parse_input("Name: buy 400, sell 800, qty 10")
        self.assertEqual(len(items), 1)
        i = items[0]
        self.assertEqual(i.name, "Name")
        self.assertEqual(i.buy, 400)
        self.assertEqual(i.sell, 800)
        self.assertEqual(i.qty, 10)
        self.assertEqual(i.cost, 4000)
        self.assertEqual(i.revenue, 8000)
        self.assertEqual(i.profit, 4000)
        self.assertEqual(i.margin, 50.0)

    def test_multiline_skips_invalid(self):
        text = "Name: buy 400, sell 800, qty 10\nbad line\nItemB: buy 100, sell 150, qty 4"
        items = parse_input(text)
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0].name, "Name")
        self.assertEqual(items[1].name, "ItemB")

    def test_decimal_prices(self):
        items = parse_input("X: buy 12.5, sell 20.0, qty 3")
        self.assertEqual(items[0].cost, 37.5)
        self.assertEqual(items[0].revenue, 60.0)
        self.assertEqual(items[0].profit, 22.5)

    def test_empty(self):
        self.assertEqual(parse_input(""), [])


class TotalsTest(unittest.TestCase):
    def setUp(self):
        self.items = parse_input(
            "Name: buy 400, sell 800, qty 10\nItemB: buy 100, sell 150, qty 4"
        )

    def test_totals(self):
        t = compute_totals(self.items)
        self.assertAlmostEqual(t["total_profit"], 4200.0)
        # (50.0 + 33.333...) / 2
        self.assertAlmostEqual(t["avg_margin"], 41.666666, places=4)
        self.assertEqual(t["best"].name, "Name")

    def test_empty_totals(self):
        t = compute_totals([])
        self.assertEqual(t["total_profit"], 0.0)
        self.assertEqual(t["avg_margin"], 0.0)
        self.assertIsNone(t["best"])


class FormatTest(unittest.TestCase):
    def test_markdown_contents(self):
        items = parse_input("Name: buy 400, sell 800, qty 10")
        md = format_markdown(items, compute_totals(items))
        self.assertIn("Item | Buy | Sell | Qty | Cost | Revenue | Profit | Margin", md)
        self.assertIn("| Name |", md)
        self.assertIn("Sum profit: `4000.00`", md)
        self.assertIn("Avg margin: `50.00%`", md)
        self.assertIn("Best item: **Name**", md)

    def test_markdown_empty(self):
        md = format_markdown([], compute_totals([]))
        self.assertIn("No valid items parsed", md)


if __name__ == "__main__":
    unittest.main()
