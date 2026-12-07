import unittest
from src.valuation import bond_price,option_payoff
class ValuationTests(unittest.TestCase):
    def test_par(self):
        self.assertAlmostEqual(bond_price(100,.05,.05,5),100)
    def test_inverse(self):
        self.assertLess(bond_price(100,.05,.06,5),100)
    def test_payoffs(self):
        self.assertEqual(option_payoff(110,100,"call"),10)
        self.assertEqual(option_payoff(90,100,"put"),10)
