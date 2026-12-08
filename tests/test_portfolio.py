"""Unit tests for the CodeAlpha Stock Portfolio Tracker."""

import csv
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import main


class TestStockPortfolioTracker(unittest.TestCase):
    """Test validation, calculations, formatting, and file export logic."""

    def test_predefined_stocks_present(self):
        for ticker in ("AAPL", "TSLA", "MSFT", "GOOG"):
            self.assertIn(ticker, main.STOCK_PRICES)
            self.assertGreater(main.STOCK_PRICES[ticker], 0)

    def test_validate_stock_symbol(self):
        self.assertEqual(main.validate_stock_symbol("aapl"), "AAPL")
        self.assertEqual(main.validate_stock_symbol("  MsFt "), "MSFT")
        self.assertIsNone(main.validate_stock_symbol(""))
        self.assertIsNone(main.validate_stock_symbol("UNKNOWN"))

    def test_validate_quantity(self):
        self.assertEqual(main.validate_quantity("5"), 5)
        self.assertEqual(main.validate_quantity(" 12 "), 12)
        self.assertIsNone(main.validate_quantity("0"))
        self.assertIsNone(main.validate_quantity("-3"))
        self.assertIsNone(main.validate_quantity("2.5"))
        self.assertIsNone(main.validate_quantity("abc"))
        self.assertIsNone(main.validate_quantity(""))

    def test_add_stock_accumulates_shares(self):
        portfolio = {}
        main.add_stock_to_portfolio(portfolio, "AAPL", 2)
        main.add_stock_to_portfolio(portfolio, "AAPL", 3)
        main.add_stock_to_portfolio(portfolio, "TSLA", 1)
        self.assertEqual(portfolio, {"AAPL": 5, "TSLA": 1})

    def test_add_stock_invalid_raises(self):
        portfolio = {}
        with self.assertRaises(ValueError):
            main.add_stock_to_portfolio(portfolio, "FAKE", 2)
        with self.assertRaises(ValueError):
            main.add_stock_to_portfolio(portfolio, "AAPL", 0)

    def test_calculate_portfolio_breakdown(self):
        portfolio = {"AAPL": 2, "TSLA": 3}  # 2*180 + 3*250 = 360 + 750 = 1110
        items, total = main.calculate_portfolio_breakdown(portfolio)
        self.assertEqual(total, 1110.00)
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["total_value"], 360.00)
        self.assertEqual(items[1]["total_value"], 750.00)

    def test_format_portfolio_summary_empty_and_non_empty(self):
        empty_msg = main.format_portfolio_summary({})
        self.assertIn("empty", empty_msg.lower())

        summary = main.format_portfolio_summary({"GOOG": 4})
        self.assertIn("GOOG", summary)
        self.assertIn("700.00", summary)
        self.assertIn("TOTAL PORTFOLIO INVESTMENT", summary)

    def test_save_portfolio_csv_and_txt(self):
        portfolio = {"AAPL": 2, "MSFT": 1}  # 360 + 420 = 780
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = os.path.join(tmpdir, "test_portfolio.csv")
            txt_path = os.path.join(tmpdir, "test_portfolio.txt")

            main.save_portfolio_csv(portfolio, csv_path)
            main.save_portfolio_txt(portfolio, txt_path)

            self.assertTrue(os.path.exists(csv_path))
            with open(csv_path, newline="", encoding="utf-8") as f:
                rows = list(csv.reader(f))
            self.assertEqual(rows[0][0], "Stock")
            self.assertEqual(rows[1], ["AAPL", "2", "180.00", "360.00"])
            self.assertEqual(rows[-1][-1], "780.00")

            self.assertTrue(os.path.exists(txt_path))
            with open(txt_path, encoding="utf-8") as f:
                content = f.read()
            self.assertIn("PORTFOLIO SUMMARY", content)
            self.assertIn("780.00", content)

    def test_save_empty_portfolio_raises(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            with self.assertRaises(ValueError):
                main.save_portfolio_csv({}, os.path.join(tmpdir, "empty.csv"))
            with self.assertRaises(ValueError):
                main.save_portfolio_txt({}, os.path.join(tmpdir, "empty.txt"))


if __name__ == "__main__":
    unittest.main()
