import unittest
from datetime import date
from src.supervision import assess_submission
class SubmissionTests(unittest.TestCase):
    def test_cases(self):
        d=date(2026,4,30)
        self.assertEqual(assess_submission(True,True,False,d,d,True),"TIMELY_EVIDENCE")
        self.assertEqual(assess_submission(True,True,False,d,date(2026,5,1),True),"LATE_EVIDENCE_REVIEW")
        self.assertEqual(assess_submission(True,False,False,d,d,True),"ABSTAIN")
        self.assertEqual(assess_submission(True,True,True,d,d,True),"ABSTAIN")
        self.assertEqual(assess_submission(False,True,False,d,d,True),"OUT_OF_SCOPE")
        self.assertEqual(assess_submission(True,True,False,d,d,None),"ABSTAIN")
