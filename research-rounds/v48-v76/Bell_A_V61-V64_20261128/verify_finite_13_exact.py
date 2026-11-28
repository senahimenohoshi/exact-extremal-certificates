#!/usr/bin/env python3
"""Pure standard-library certificate: 13 explicit unit vectors in R^5 yield
symmetrized Clifford trace-distance energy above the entire uniform S^3 value
(e_4=64/(15*pi)). All arithmetic and square-root enclosures are exact rationals.
"""
from fractions import Fraction as Q
from math import isqrt
import json
from pathlib import Path
root=Path(__file__).resolve().parent
P=json.loads((root/'finite_13_witness.json').read_text())['vectors']
assert len(P)==13 and all(len(v)==5 for v in P)

N=len(P)
scale=10**12

def down_sqrt(x):
    assert x>=0
    # floor(sqrt(x)*scale)/scale, using only exact integer arithmetic
    return Q(isqrt((x.numerator*scale*scale)//x.denominator),scale)

def lo_kernel(a,b):
    x=sum(u*u for u in a)
    y=sum(u*u for u in b)
    t=abs(sum(u*v for u,v in zip(a,b)))
    # sqrt(x*y) >= L/scale
    L=isqrt(x*y*scale*scale)
    assert L>0
    z_upper=min(Q(1,1),Q(t*scale,L))
    inner=down_sqrt(1-z_upper*z_upper)
    return down_sqrt(1+inner)

s=sum((lo_kernel(P[i],P[j]) for i in range(N) for j in range(i+1,N)),Q(0))
E_low=Q(1,N)+Q(2,N*N)*s
# The elementary certified lower bound pi>157/50 implies e4=64/(15*pi)<640/471.
e4_upper=Q(640,471)
assert E_low>e4_upper
print('N=',N,'k=5, integer coordinate magnitude<=',max(abs(a) for v in P for a in v))
print('Strict rational energy lower bound:',E_low)
print('Rational lower bound decimal:',float(E_low))
print('Conservative sphere benchmark upper 640/471:',float(e4_upper))
print('Strict rational separation >=',float(E_low-e4_upper))
print('Stronger actual benchmark e4=64/(15*pi) approx 1.35812218105084')
print('ALL EXACT 13-POINT CERTIFICATES PASSED')
