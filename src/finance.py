"""Educational calculations; rates expressed as decimals."""
from math import isfinite

def future_value(pv, rate, periods):
    if not all(map(isfinite, (pv, rate, periods))) or rate <= -1 or periods < 0:
        raise ValueError("invalid inputs")
    return pv * (1 + rate) ** periods

def present_value(fv, rate, periods):
    return fv / future_value(1, rate, periods)

def real_return(nominal, inflation):
    if inflation <= -1:
        raise ValueError("invalid inflation")
    return (1 + nominal) / (1 + inflation) - 1

def portfolio_return(weights, returns):
    if len(weights) != len(returns) or abs(sum(weights)-1) > 1e-9:
        raise ValueError("weights must sum to one")
    return sum(w*r for w,r in zip(weights,returns))

def running_yield(coupon, price):
    if price <= 0:
        raise ValueError("price must be positive")
    return coupon / price

def capm(rf, beta, market):
    return rf + beta*(market-rf)

def sharpe(excess_return, volatility):
    if volatility <= 0:
        raise ValueError("positive volatility required")
    return excess_return / volatility
