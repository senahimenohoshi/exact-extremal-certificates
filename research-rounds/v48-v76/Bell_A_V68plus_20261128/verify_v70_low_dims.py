#!/usr/bin/env python3
"""Exact elementary bounds for N_min(1)=2 and N_min(2)=4.
Uses known BLRS formulas e1=2/sqrt(3), e2=pi/sqrt(6), with rational bounds for pi.
"""
from fractions import Fraction as Q
# N_min(1)=2: N=1 energy1 vs e1>1, orthogonal pair has E2=(1+sqrt2)/2>e1.
assert Q(3)>Q(12,7)**2  # sqrt3>12/7 -> e1<7/6
assert Q(2)>Q(7,5)**2  # sqrt2>7/5 -> E2>6/5
assert Q(6,5)>Q(7,6)
# N_min(2)=4: e2=pi/sqrt6. lower pi>157/50, upper sqrt6<49/20.
assert Q(6)<Q(49,20)**2
E2_lower=Q(157,50)/Q(49,20)  # e2>314/245
# For N<=3, generic K<=sqrt2<283/200=1.415
assert Q(2)<Q(283,200)**2
E3_upper=(1+2*Q(283,200))/3
assert E3_upper<E2_lower
# Upper e2<22/7 / (61/25) = 550/427
assert Q(6)>Q(61,25)**2
E2_upper=Q(22,7)/Q(61,25)
# Regular tetrahedron E4=1/4+3/4*sqrt(1+sqrt(8/9)).
# sqrt(1+sqrt(8/9)) > 139/100 iff 8/9 > ((139/100)^2 -1)^2.
assert Q(8,9)>(Q(139,100)**2-1)**2
E4_lower=Q(1,4)+Q(3,4)*Q(139,100)
assert E4_lower>E2_upper
print('V70 low-dimensional N_min(1)=2, N_min(2)=4 PASSED')
print('N<=3 upper',E3_upper,'< e2 lower',E2_lower)
print('N=4 tetra lower',E4_lower,'> e2 upper',E2_upper)
