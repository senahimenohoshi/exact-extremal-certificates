#!/usr/bin/env python3
"""Standalone integer certificates for newly closed D_n cases in manuscript V4.

No SciPy, numpy, MILP, annealing, or floating point operations are required.
The proof of the universal bound is in the LaTeX manuscript. This script verifies
n=19,...,27, 31, 32 by matching a one-bit feasible signed permutation to that bound.
"""
from math import gcd

WITNESSES = {
 19:(0, 15, 18, -17, -3, -16, 12, -11, -2, 8, -13, 14, 1, -4, 10, 6, -9, -7, 5),
 20:(17, 2, 16, 11, 0, 18, -4, 13, 19, -15, -10, 14, 12, -3, 7, -8, -5, -1, -9, -6),
 21:(0, -12, 19, 17, -7, 2, 10, -20, 14, 16, -18, -15, -6, -11, 13, -5, 8, 1, -4, 9, -3),
 22:(7, 19, 4, -13, -21, -8, 10, 17, -20, -5, 18, 14, -12, 2, -16, 15, 11, -6, -9, -1, 3, 0),
 23:(21, 0, -2, 20, -16, -14, 22, 17, 8, -15, 1, 18, -19, 7, -11, 12, 3, -13, -4, -9, 6, 10, -5),
 24:(11, -22, -19, -6, 21, 1, 8, -23, -12, -18, 0, 17, -13, -20, -14, 16, 4, 10, 15, 5, 2, -3, -9, 7),
 25:(24, -17, -2, -23, 3, 18, 21, 8, 22, 19, -11, 0, -16, -4, -20, -5, 10, -14, 15, 12, -7, 13, -1, -9, -6),
 26:(-21, -9, 4, -20, -24, -8, -19, 0, 22, -25, -10, 17, -23, 13, -18, -1, -15, -7, 14, 16, 12, 3, 5, 11, -6, -2),
 27:(6, -19, 25, -16, -4, 9, -26, 21, -23, -7, 13, 24, -22, -17, 3, 15, -5, -20, -10, 18, 11, -14, 12, -2, 0, 8, -1),
 31:(30, 6, -25, -28, 18, 26, 29, -17, 8, 3, -7, 22, 2, 14, -27, -21, -16, 24, -20, 1, 23, 13, -4, -19, -15, 12, -9, 11, 0, -5, 10),
 32:(0, 29, -5, -31, -11, -19, -24, 28, -12, 15, 21, 14, 22, 27, -30, -2, -25, -18, 26, 23, 7, 20, -1, -17, -13, -8, -16, -4, 10, -9, 3, 6),
}

def witness_score(t):
    n=len(t)
    return sum(max(i+j,abs(t[i]+t[j]))+max(j-i,abs(t[i]-t[j]))
               for i in range(n) for j in range(i+1,n))

def delta(n,a=12,b=17):
    return sum(min((b*j)%a,(-b*j)%a)**2 for j in range(n))

def exact_upper(n,a=12,b=17):
    assert gcd(a,b)==1
    N=n*(n-1)*(2*n-1)//6
    return ((2*a*a+b*b)*N-delta(n,a,b))//(a*b)

def check():
    for n,t in WITNESSES.items():
        assert len(t)==n and sorted(map(abs,t))==list(range(n)),(n,t)
        score=witness_score(t)
        ub=exact_upper(n)
        assert score==ub, (n,score,ub)
        print(f'D_{n}: exact one-bit classical value {score}; delta_12,17={delta(n)}; quantum={n*(n-1)**2}; PASS')
    print('All 11 V4 exact certificates passed using integer-only Python.')

if __name__=='__main__':check()
