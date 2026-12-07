"""Two-state educational Bayesian filter, fixed illustrative parameters."""
def update_risk(prior, observation, sensitivity=.8, false_positive=.1):
    if not all(0<=x<=1 for x in (prior,sensitivity,false_positive)) or observation not in (True,False):
        raise ValueError('invalid probability or observation')
    a,b=(sensitivity,false_positive) if observation else (1-sensitivity,1-false_positive)
    total=prior*a+(1-prior)*b
    if total==0: raise ValueError('impossible observation')
    return prior*a/total

def temporal_filter(observations, initial=.1, persistence=.8, onset=.05):
    if not all(0<=x<=1 for x in (initial,persistence,onset)): raise ValueError('invalid transition')
    p=initial
    result=[]
    for i,obs in enumerate(observations):
        if i: p=p*persistence+(1-p)*onset
        p=update_risk(p,obs)
        result.append(p)
    return result
