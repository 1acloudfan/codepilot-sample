import subprocess
import sys
import unittest
from decimal import Decimal
from io import StringIO

from ledger.report import totals


class ReportTests(unittest.TestCase):
    def test_grouping(self):
        rows = StringIO("category,amount\nA,0.1\nB,2\nA,0.2\n")
        self.assertEqual(totals(rows), {"A": Decimal("0.30"), "B": Decimal("2")})

    def test_refund(self):
        rows = StringIO("category,amount\nFood,4\nFood,-1.25\n")
        self.assertEqual(totals(rows)["Food"], Decimal("2.75"))

    def test_empty_report(self):
        self.assertEqual(totals(StringIO("category,amount\n")), {})

    def test_example_cli(self):
        output = subprocess.check_output(
            [sys.executable, "-m", "ledger", "data/example.csv"], text=True
        )
        self.assertEqual(output, "Food: 15.75\nTravel: 20.00\n")

    def test_regression(self):
        rows = StringIO("category,amount\nFood,10\n Food ,5\n")
        self.assertEqual(totals(rows), {"Food": Decimal("15")})
