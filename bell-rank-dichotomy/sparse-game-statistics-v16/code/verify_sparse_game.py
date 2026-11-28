#!/usr/bin/env python3
"""Independent exact verification of the sparse D_n Gram Bell game.
Standard library only. Enumerates small dimensions and checks closed forms.
"""
from fractions import Fraction as F
from itertools import combinations,product

def roots(n):
    return [(i,j,s) for i,j in combinations(range(n),2) for s in (1,-1)]

def gram_entry(a,b):
    i,j,s=a;k,l,t=b
    return F((i==k)+t*(i==l)+s*(j==k)+s*t*(j==l),2)

def check(n):
    R=roots(n); m=n*(n-1)
    vals=[gram_entry(a,b) for a in R for b in R]
    nz=sum(v!=0 for v in vals)
    W=sum(abs(v) for v in vals)
    Frob=sum(v*v for v in vals)
    assert nz==m*(4*n-7),(n,nz)
    assert W==m*(2*n-3),(n,W)
    assert Frob==m*(n-1),(n,Frob)
    assert set(vals)<=set(map(F,[-1,-F(1,2),0,F(1,2),1]))
    for a in R:
        row=[gram_entry(a,b) for b in R]
        assert sum(v!=0 for v in row)==4*n-7
        assert sum(abs(v) for v in row)==2*n-3
        assert sum(v*v for v in row)==n-1
        assert sum(abs(v)==1 for v in row)==1
        assert sum(abs(v)==F(1,2) for v in row)==4*(n-2)
    return n,m,m*m,nz,W,Frob

if __name__=='__main__':
    for n in range(4,13):
        print('PASS n=%d m=%d total=%d nonzero=%d W=%s Frobenius2=%s'%check(n))
    print('PASS complete sparse-game combinatorics')
