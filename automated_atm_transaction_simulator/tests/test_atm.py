"""Basic tests for ATM transaction helpers."""

import unittest
from decimal import Decimal
from unittest.mock import patch

from main import deposit, withdraw, read_amount


class ATMTests(unittest.TestCase):
    @patch("builtins.input", return_value="200")
    def test_successful_withdrawal(self, _mock_input):
        self.assertEqual(withdraw(Decimal("1000.00")), Decimal("800.00"))

    @patch("builtins.input", return_value="1200")
    def test_withdrawal_over_balance(self, _mock_input):
        self.assertEqual(withdraw(Decimal("1000.00")), Decimal("1000.00"))

    @patch("builtins.input", return_value="300.50")
    def test_successful_deposit(self, _mock_input):
        self.assertEqual(deposit(Decimal("1000.00")), Decimal("1300.50"))

    @patch("builtins.input", return_value="abc")
    def test_invalid_amount(self, _mock_input):
        self.assertIsNone(read_amount("Amount: "))


if __name__ == "__main__":
    unittest.main()
