import unittest
from src.risk import update_risk,temporal_filter
class RiskTests(unittest.TestCase):
    def test_bayes(self):
        self.assertAlmostEqual(update_risk(.1,True),.08/.17)
    def test_sequence(self):
        p=temporal_filter([True,True,False])
        self.assertGreater(p[1],p[0])
        self.assertLess(p[2],p[1])
    def test_invalid(self):
        with self.assertRaises(ValueError): update_risk(-1,True)
