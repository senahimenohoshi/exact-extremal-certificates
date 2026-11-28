#!/usr/bin/env python3
"""Exact rational-interval checks of V93's d=8 two-block feasibility and
its sharp d=20 three-block continuous no-go (strengthens V92)."""
from fractions import Fraction as Q
from math import isqrt
S=10**30
r2lo=Q(isqrt(2*S*S),S)
r2hi=r2lo+Q(1,S)

def atan_bounds(n,k=25):
 vals=[Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(2*k+2)]
 high=sum(vals[:2*k+1]);return high+vals[2*k+1],high
l5,h5=atan_bounds(5); l239,h239=atan_bounds(239)
pi_lo=16*l5-4*h239;pi_hi=16*h5-4*l239

e4lo=Q(64,15)/pi_hi
e6hi=Q(4096,945)/pi_lo
e7=Q(320,231)
e19=Q(57933824,41250615)
E8lo=(r2lo+e4lo)/2
assert E8lo>e7

def E_block(s,es):
 deltas=[s-e for e in es]
 return s-1/sum(1/x for x in deltas)
E20hi=E_block(r2hi,[e6hi,e7,e7])
assert E20hi<e19
print('PASS: exact continuous 4+4 orthogonal block maximum strictly exceeds e_7')
print('Certified E*_8 - e_7 >',float(E8lo-e7))
print('PASS: exact continuous 6+7+7 orthogonal block maximum strictly below e_19')
print('Certified e_19 - E*_20 >',float(e19-E20hi))
print('All tests based only on Fraction + isqrt and Machin alternating rational bounds')
