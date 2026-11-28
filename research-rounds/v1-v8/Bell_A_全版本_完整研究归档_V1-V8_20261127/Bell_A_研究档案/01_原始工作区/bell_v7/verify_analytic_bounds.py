#!/usr/bin/env python3
"""Pure rational arithmetic for the two new analytic thresholds.
The continuous mathematical proof of the five-dimensional distance-energy
upper bound is in V7_rank_threshold_note.tex; not replaced by this file.
"""
from fractions import Fraction as F
R2_LOW=F(1414213562373,10**12)
R2_UP=F(1414213562374,10**12)
assert R2_LOW**2<2<R2_UP**2
c5=F(1152,1225)
# Available classical lower bound: (n-1)[(2 sqrt 2/3)(n-2)+1] *n.
# For n>=762 it exceeds c5 n^3 if D(n)>0 below.
def delta(n,r):
 return (n-1)*(F(2,3)*r*(n-2)+1)-c5*n*n

def derivative(n,r):
 return 2*(F(2,3)*r-c5)*n+1-2*r
assert delta(761,R2_UP)<0 # demonstrates threshold of this particular comparison
assert delta(762,R2_LOW)>0
assert derivative(762,R2_LOW)>0
assert (F(2,3)*R2_LOW-c5)>0
print('PASS: for all n >= 762, L_1bit(D_n) > (1152/1225) n^3 >= rank-5 vector quantum score.')

# Pi < 355/113 is a classic rational upper bound.
# e6=4096/(945*pi), k6 sphere construction score >= (e6^2/2) n(n-1)^2
PI_UP=F(355,113)
c6_LO=(F(4096,945)/PI_UP)**2/2
assert c6_LO>F(2,3)*R2_UP
assert c6_LO*53>R2_UP*F(107,3) # n=54: (n-1)*c6 > (2n-1)*sqrt2/3
assert c6_LO*52<R2_UP*F(105,3) # n=53 does not follow from these bounds
print('PASS: for all n >= 54, the rank-6 random-sphere strategy exceeds classical Cauchy upper bound.')
print('PASS: all comparisons exact over rational numbers; no floating point used.')
