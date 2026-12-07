"""Annual coupon bond and European option expiry payoffs."""
def bond_price(face,coupon_rate,yield_rate,years):
    if face<=0 or coupon_rate<0 or yield_rate<=-1 or not isinstance(years,int) or years<1:
        raise ValueError("invalid bond inputs")
    return sum(face*coupon_rate/(1+yield_rate)**t for t in range(1,years+1))+face/(1+yield_rate)**years

def option_payoff(spot,strike,kind):
    if min(spot,strike)<0 or kind not in ("call","put"):
        raise ValueError("invalid option inputs")
    return max(0,spot-strike) if kind=="call" else max(0,strike-spot)
