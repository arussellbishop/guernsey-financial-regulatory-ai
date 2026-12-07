import unittest
from src.finance import future_value, present_value, real_return, portfolio_return, running_yield, capm, sharpe

class FinanceTests(unittest.TestCase):
    def test_compounding(self):
        self.assertAlmostEqual(future_value(20000,.06,3),23820.32)
        self.assertAlmostEqual(present_value(11025,.05,2),10000)
    def test_returns(self):
        self.assertAlmostEqual(real_return(.08,.03),.04854368932)
        self.assertAlmostEqual(portfolio_return([.6,.4],[.1,.05]),.08)
        self.assertAlmostEqual(running_yield(50,950),50/950)
        self.assertAlmostEqual(capm(.02,1.2,.08),.092)
        self.assertAlmostEqual(sharpe(.06,.12),.5)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            running_yield(50,0)
        with self.assertRaises(ValueError):
            portfolio_return([.5],[.1])

if __name__ == "__main__":
    unittest.main()
