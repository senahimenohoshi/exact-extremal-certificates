#!/usr/bin/env python3
"""Reproducible conditional-statistics calculations for the D_n sparse Bell game.
Not a physics proof. Hoeffding bounds are sufficient, not minimal sample counts.
"""
import math
import csv
from pathlib import Path
from fractions import Fraction
OUT=Path(__file__).resolve().parent.parent/'data'/'sample_examples.csv'

# Upper classical bounds: exact for n=10,15,20; rigorous loose bound for n=29.
EXAMPLES=[(10,805,1.0),(15,2870,.99),(20,6985,.99933),(29,21816,.96)]

def kl(p,q):
    if not (0<q<1 and 0<p<1):raise ValueError((p,q))
    return p*math.log(p/q)+(1-p)*math.log((1-p)/(1-q))

def result(n,L,eta,alpha=.05):
    m=n*(n-1);W=m*(2*n-3);Q=m*(n-1)
    quantum=eta*Q; gap=quantum-L
    p0=(1+L/W)/2;p1=(1+quantum/W)/2
    assert -1<eta<=1 and gap>0
    # Hoeffding threshold at the quantum expectation, not a guarantee of test power.
    single=int(math.ceil(2*(W/gap)**2*math.log(1/alpha)))
    # Conservative 1-alpha confidence and 1-beta power for beta=alpha:
    # splitting the Bell-score gap in half; two Hoeffding one-sided deviations.
    high_power=int(math.ceil(8*(W/gap)**2*math.log(1/alpha)))
    kl_as_observed=int(math.ceil(math.log(1/alpha)/kl(p1,p0)))
    return dict(n=n,m=m,W=W,Q=Q,upper_classical=L,visibility=eta,
       measured_quantum=quantum,margin=gap,p_classical_upper=p0,
       p_quantum=p1,hoeffding_at_mean=single,conservative_two_sided=high_power,
       KL_at_mean=kl_as_observed)

def sufficient_n(eta):
    c=2*math.sqrt(2)/3
    if not c<eta<=1: raise ValueError('must exceed asymptotic limit c')
    q=(eta-math.sqrt(2)/3)/(eta-c)
    return int(math.floor(q)+1)

if __name__=='__main__':
    assert sufficient_n(1)==10
    assert sufficient_n(.96)==29
    rows=[result(*e) for e in EXAMPLES]
    OUT.parent.mkdir(parents=True,exist_ok=True)
    with OUT.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    for r in rows:print('n=%d m=%d W=%d margin=%.6f 5%% Hoeffding_mean=%d 95%% power_conservative=%d KL_mean=%d'%
                (r['n'],r['m'],r['W'],r['margin'],r['hoeffding_at_mean'],r['conservative_two_sided'],r['KL_at_mean']))
    c=2*math.sqrt(2)/3
    for eta in [1,.96]:
        delta=(eta-c)/4
        N=math.ceil(math.log(20)/(2*delta*delta))
        print(f'eta={eta}: analytic guaranteed separation for n>={(sufficient_n(eta))}; asymptotic Hoeffding at mean ~{N:,} shots')
