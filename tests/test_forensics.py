import unittest
from src.forensics import robust_amount_flags, concentration
class ForensicsTests(unittest.TestCase):
    def test_outlier(self):
        self.assertEqual(robust_amount_flags([9,10,11,12,100]),[False,False,False,False,True])
    def test_abstain(self):
        self.assertEqual(robust_amount_flags([10,10,10]),[None,None,None])
    def test_concentration(self):
        self.assertAlmostEqual(concentration([1,1,1,1]),.25)
