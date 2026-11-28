#!/usr/bin/env python3
"""Exact design moment checks and the V71 critical algebraic coefficient."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import sympy as sp
# R^4 maximal real MUB example, vectors normalized by 2 (allow components 2 in standard basis)
H=[(1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1)]
std=[tuple(2 if k==j else 0 for k in range(4)) for j in range(4)]
D=lambda v:(-v[0],v[1],v[2],v[3])
vecs=std+H+[D(v) for v in H]
N=12;d=4
assert all(sum(x*x for x in row)==4 for row in vecs)
M2=Q(0);M4=Q(0)
for a,b in product(vecs,repeat=2):
 z=Q(sum(x*y for x,y in zip(a,b)),4)
 M2+=z*z
 M4+=z**4
M2/=N*N;M4/=N*N
assert M2==Q(1,4),(M2,Q(1,4))
assert M4==Q(3,d*(d+2)),(M4,Q(3,d*(d+2)))
# Coefficient comparison of V67 and the asymptotically incoherent 2-design kernel.
s2=sp.sqrt(2)
c0=sp.Rational(107,16)-4*s2
loss=1-sp.Rational(107,128)*s2
assert sp.simplify(-loss/(s2/8)-c0)==0
print('V71 exact real-projective-design moment test d=4,N=12 PASSED')
print('M2=',M2,'M4=',M4)
print('conditional design threshold c0=',float(c0))
