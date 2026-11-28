#!/usr/bin/env python3
"""Self-contained exact-integer certificates for one-bit D_n Gram Bell bounds.

No external packages or stochastic search required. Verifies each signed-permutation
witness and the universal rational-grid upper bound. From 2026-11-27 research exploration.
"""
from math import gcd

WITNESSES = {
    4: (1, -3, 2, 0),
    5: (0, -3, 4, -2, 1),
    6: (0, -3, -5, 4, 2, -1),
    7: (-3, -6, 2, -1, 5, -4, 0),
    8: (0, 7, -5, 2, 6, -4, 1, -3),
    9: (4, -1, -8, 5, -7, -3, 6, 0, 2),
    10: (9, 2, 8, -1, 7, -5, 6, 0, -3, -4),
    11: (10, 8, 1, -9, 0, -3, 6, -7, 5, -2, 4),
    12: (-1, -6, -10, -3, -11, -8, 9, 7, 4, -5, 0, 2),
    13: (4, 2, -9, 11, -10, 12, 3, 6, -7, -8, 0, 5, -1),
    14: (0, 5, -9, 13, 6, -8, -11, 12, -10, 2, 7, 3, -4, -1),
    15: (11, -2, 1, 7, 14, 12, -10, 13, 8, -9, -4, 3, -5, 0, -6),
    16: (0, 15, 5, 14, 8, -10, -7, 13, -12, -1, 11, 3, -9, 6, -4, -2),
    17: (-11,-16,-5,3,14,-4,8,13,-15,12,-10,-7,-2,0,9,-6,1),
    18: (0,-14,-13,16,1,-12,17,-3,9,15,-11,4,8,-10,-5,6,-2,-7),
}

# Rational certificates; all upper bounds are valid for all positive a,b.
RATIONAL = {4: (2, 3), 5: (2, 3), 6: (2, 3), 7: (12, 17)}
RATIONAL.update({n: (5, 7) for n in range(8, 19)})

def bell_score(w):
    """One-bit strategy after fixing Bob's first response s=(0,...,n-1)."""
    return sum(max(i+j, abs(w[i]+w[j]))
               + max(j-i, abs(w[i]-w[j]))
               for i in range(len(w)) for j in range(i+1, len(w)))

RATIONAL[18] = (12, 17)

def delta(n, a, b):
    """Sum of squared distances of b*j from a*Z, computed as integers."""
    return sum(min(b*j % a, (-b*j) % a)**2 for j in range(n))

def cert_bound(n, a, b):
    N = n*(n-1)*(2*n-1)//6
    D = delta(n,a,b)
    return ((2*a*a+b*b)*N-D)//(a*b), N, D

def run():
    print('n  a  b    N  defect  strict_upper  witness   quantum   Q-L')
    results=[]
    for n,w in WITNESSES.items():
        assert len(w)==n
        assert sorted(map(abs,w))==list(range(n)), (n,w)
        a,b=RATIONAL[n]
        u,N,D=cert_bound(n,a,b)
        lower=bell_score(w)
        Q=n*(n-1)**2
        assert u==lower, (n, u, lower)
        print(f'{n:2d} {a:2d} {b:2d} {N:5d} {D:7d} {u:13d} {lower:8d} {Q:9d} {Q-lower:5d}')
        results.append((n,u,Q))
    assert all(q<=b for n,b,q in results if n<=9)
    assert all(q>b for n,b,q in results if n>=10)
    print('PASS: all n=4..18 tight integer certificates, witnesses, and quantum threshold.')

if __name__=='__main__':run()
