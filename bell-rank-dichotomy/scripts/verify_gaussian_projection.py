#!/usr/bin/env python3
"""Rational check of a separate Gaussian-projection existence proof.
For k=7 and rho=1/2, the expected cosine of two normalized correlated
Gaussian vectors is g7 = 256/(175*pi)*2F1(1/2,1/2;9/2;1/4).
The first five positive terms give a rigorous lower bound using pi<355/113.
For n>=197 the expected rank-seven Bell score exceeds the Cauchy bound.
"""
from fractions import Fraction
pi_upper=Fraction(355,113)
sqrt2_upper=Fraction(1414213563,10**9)
assert pi_upper>Fraction(3141592653589793,10**15)
assert sqrt2_upper**2>2
s=term=Fraction(1)
for j in range(1,5):
 term=term*Fraction(2*j-1,2)**2 / (Fraction(2*j+7,2)*j*4)
 s+=term
assert s==Fraction(42790741,42172416)
g_lower=Fraction(256,175)/pi_upper*s
assert g_lower==Fraction(690764819,1462032000)
def difference(n):
 return 1+2*(n-2)*g_lower - sqrt2_upper*Fraction(2*n-1,3)
assert difference(197)>0
assert difference(197)-difference(196)>0
assert 2*g_lower>2*sqrt2_upper/3
print('g_7(1/2) >',g_lower,'=',float(g_lower))
print('n=197 margin in normalized per-root bracket >',float(difference(197)))
print('positive linear slope >',float(2*g_lower-2*sqrt2_upper/3))
print('PASS: Gaussian projection yields existence of d=8 quantum violation for all n >=197.')
print('Stronger certificate verify_infinite_d8.py yields all n >=20 without hypergeometric identities.')
