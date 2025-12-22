import unittest
from src.shopping import get_total

class TestGetTotal(unittest.TestCase):
    
    def test_basic_case(self):
        costs = {'socks': 5, 'shoes': 60, 'sweater': 30}
        self.assertEqual(get_total(costs, ['socks', 'shoes'], 0.09), 70.85)

    def test_ignore_unknown_items(self):
            costs = {'apple': 1}
            self.assertEqual(get_total(costs, ['apple', 'banana'], 0.10), 1.10)

    def test_empty_items(self):
        costs = {'apple': 1}
        self.assertEqual(get_total(costs, [], 0.20), 0.00)

    def test_zero_tax(self):
        costs = {'pen': 2}
        self.assertEqual(get_total(costs, ['pen'], 0), 2.00)