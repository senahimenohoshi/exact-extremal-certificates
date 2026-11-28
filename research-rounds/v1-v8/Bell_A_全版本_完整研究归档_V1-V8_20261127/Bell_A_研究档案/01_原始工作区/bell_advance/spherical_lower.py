#!/usr/bin/env python3
"""Deterministic seeded experiment for the signed-rank spherical construction.
The theorem in the manuscript does not depend on the random experiment.
"""
import argparse
import math
import random

def signed_ranks(v):
    ans=[0]*len(v)
    for rank,i in enumerate(sorted(range(len(v)),key=lambda i: abs(v[i]))):
        ans[i]=rank if v[i]>=0 else -rank
    return ans

def sample(n,seed):
    r=random.Random(seed)
    X=[];Y=[]
    for _ in range(n):
        z=2*r.random()-1
        theta=2*math.pi*r.random()
        rad=math.sqrt(1-z*z)
        X.append(rad*math.cos(theta))
        Y.append(rad*math.sin(theta))
    K=1/math.sqrt(2)
    S=signed_ranks(X);T=signed_ranks(Y)
    P=signed_ranks([(x+y)*K for x,y in zip(X,Y)])
    Q=signed_ranks([(x-y)*K for x,y in zip(X,Y)])
    F=sum(p*(s+t)+q*(s-t) for p,q,s,t in zip(P,Q,S,T))
    N=n*(n-1)*(2*n-1)//6
    C=2*math.sqrt(2)*N
    assert sorted(map(abs,S))==list(range(n))
    assert sorted(map(abs,T))==list(range(n))
    assert sorted(map(abs,P))==list(range(n))
    assert sorted(map(abs,Q))==list(range(n))
    assert F <= C+1e-6
    return F,C,C-F

if __name__=='__main__':
    for n in (20,50,100,300,1000,3000,10000):
        v,c,g=sample(n,20261127+n)
        print(f'n={n:5d}: rank-witness={v:16,d}, Cauchy={c:16,.2f}, relative={v/c:.6f}, deficit/n^2={g/n**2:.6f}, provable guaranteed ratio>={1-(math.sqrt(2)*n*(n-1))/c:.6f}')
