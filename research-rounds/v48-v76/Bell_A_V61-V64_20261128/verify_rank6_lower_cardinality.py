#!/usr/bin/env python3
"""Pure rational Welch/Jensen exclusion: N<=18 equally weighted unit vectors
in R^6 have energy < global optimal R^5 sphere energy 48/35."""
from fractions import Fraction as Q
from math import isqrt

def sqrt_up(q):
 s=10**13
 x=Q(isqrt((q.numerator*s*s)//q.denominator),s)
 return x if x*x>=q else x+Q(1,s)

bound=Q(48,35)
for N in range(1,19):
 k=6;w=Q(max(0,N-k), k*(N-1)) if N>1 else Q(0)
 upper=Q(1,N)+Q(N-1,N)*sqrt_up(1+sqrt_up(1-w))
 assert upper<bound,(N,float(upper),float(bound))
 print(f'N={N:2d} upper={float(upper):.12f} < 48/35={float(bound):.12f}')
print('ALL N<=18 IMPOSSIBILITY CERTIFICATES PASSED')
