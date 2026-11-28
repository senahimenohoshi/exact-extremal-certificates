#!/usr/bin/env python3
"""Generate sparse D_n game rounds and toy outcomes for the ideal noisy Gram correlation.
Not a device-independent simulation of a physical experiment.
"""
import random
import argparse
from verify_sparse_game import gram_entry

def sample_round(n, eta, rng):
    i,j=sorted(rng.sample(range(n),2))
    s=rng.choice((-1,1))
    x=(i,j,s)
    if rng.randrange(2*n-3)==0:
        y=x
    else:
        # All 2(n-2) edges sharing exactly one endpoint, two signs each.
        others=[k for k in range(n) if k not in (i,j)]
        shared=rng.choice((i,j))
        other=rng.choice(others)
        k,l=sorted((shared,other))
        y=(k,l,rng.choice((-1,1)))
    c=gram_entry(x,y)
    assert c!=0
    # Construct a toy pair of +-1 outputs with E[ab | x,y] = eta * c.
    a=rng.choice((-1,1))
    ab=1 if rng.random()<(1+eta*float(c))/2 else -1
    b=a*ab
    win=(ab==(1 if c>0 else -1))
    return x,y,a,b,win

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=29);p.add_argument('--eta',type=float,default=.96)
    p.add_argument('--shots',type=int,default=100000);p.add_argument('--seed',type=int,default=20261128)
    a=p.parse_args();assert a.n>=4 and 0<=a.eta<=1
    r=random.Random(a.seed)
    wins=sum(sample_round(a.n,a.eta,r)[-1] for _ in range(a.shots))
    q=a.n*(a.n-1)**2;w=a.n*(a.n-1)*(2*a.n-3)
    expected=(1+a.eta*q/w)/2
    print('n=',a.n,'shots=',a.shots,'observed win rate=',wins/a.shots,'expected=',expected)
