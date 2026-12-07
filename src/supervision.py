"""Bounded educational evidence assessment, not legal determination."""
from datetime import date

def assess_submission(applicable, trusted, contradictory, deadline, received, return_received):
    if applicable is False:
        return "OUT_OF_SCOPE"
    if applicable is not True or trusted is not True or contradictory is not False:
        return "ABSTAIN"
    if not isinstance(deadline,date) or not isinstance(received,date) or return_received is not True:
        return "ABSTAIN"
    return "TIMELY_EVIDENCE" if received <= deadline else "LATE_EVIDENCE_REVIEW"
