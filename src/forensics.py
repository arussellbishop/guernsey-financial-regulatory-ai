"""Synthetic educational indicators, not findings of financial crime."""
from statistics import median

def robust_amount_flags(amounts, threshold=3.5):
    if not amounts or threshold <= 0:
        raise ValueError("nonempty amounts and positive threshold required")
    centre = median(amounts)
    mad = median(abs(x-centre) for x in amounts)
    if mad == 0:
        return [None for _ in amounts]
    return [abs(.67448975*(x-centre)/mad) > threshold for x in amounts]

def concentration(amounts):
    if any(x < 0 for x in amounts) or sum(amounts) <= 0:
        raise ValueError("positive total and nonnegative amounts required")
    total = sum(amounts)
    return sum((x/total)**2 for x in amounts)
