#!/usr/bin/env python3
"""Standard-library certificate: N<=11 equally weighted spin-factor vectors
in R^5 cannot exceed the full uniform 4-generator sphere energy e4.
Uses real Welch frame bound and strict rational sqrt enclosures.
"""
from fractions import Fraction as Q
from math import isqrt

def sqrt_upper(frac,precision=10**12):
    assert frac>=0
    floor=isqrt(frac.numerator*precision*precision//frac.denominator)
    val=Q(floor,precision)
    if val*val<frac:val+=Q(1,precision)
    assert val*val>=frac
    return val

# K(z)=sqrt(1+sqrt(1-z^2)), concave decreasing in z^2.
# Welch bound: pairwise mean z^2 >= max(0,(N-k)/(k*(N-1))).
# score<=1/N + (N-1)/N * K(sqrt(W)).
# pi < 22/7 means e4=64/(15pi)>224/165.
threshold=Q(224,165)
for N in range(1,12):
    k=5
    w=Q(max(0,N-k),k*(N-1)) if N>1 else Q(0)
    upper=Q(1,N)+Q(N-1,N)*sqrt_upper(1+sqrt_upper(1-w))
    assert upper<threshold,(N,upper,threshold)
    print(f'N={N:2} upper<={float(upper):.12f} <224/165={float(threshold):.12f}')
print('ALL N<=11 RATIONAL CARDINALITY EXCLUSIONS PASSED')
