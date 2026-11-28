#!/usr/bin/env python3
"""Exact rational certificates for the Gold-coset finite support results."""
from fractions import Fraction as Q
from math import factorial,isqrt

S=10**24

def floor_sqrt(x):
    assert x>=0
    return Q(isqrt(x.numerator*S*S//x.denominator),S)

def ceil_sqrt(x):
    a=floor_sqrt(x)
    return a if a*a==x else a+Q(1,S)

def e_odd(k):
    assert k>=3 and k%2
    s=(k-1)//2
    return Q(2**(2*s)*factorial(2*s)**3, factorial(s)**2*factorial(4*s))

def enclose(q,m):
    assert q in [8,32,128] and 1<=m<=q
    alpha=Q(m-1,2*m)
    coeff=1-Q(1,m*q)-alpha
    assert coeff>0
    fl=floor_sqrt(1+floor_sqrt(1-Q(2,q)))
    fu=ceil_sqrt(1+ceil_sqrt(1-Q(2,q)))
    return coeff*floor_sqrt(Q(2))+Q(1,m*q)+alpha*fl, coeff*ceil_sqrt(Q(2))+Q(1,m*q)+alpha*fu

for q, m_pass, m_fail in [(8,6,5),(32,31,30)]:
    lower,_=enclose(q,m_pass)
    _,upper=enclose(q,m_fail)
    e=e_odd(q-1)
    assert lower>e,(q,m_pass,'pass')
    assert upper<e,(q,m_fail,'fail')
    print('PASS q=',q,'first_success_m=',m_pass,'N=',q*m_pass,
          'certified_success_margin>',float(lower-e),
          'previous_m_failure_margin>',float(e-upper))
_,up=enclose(128,128)
e=e_odd(127)
assert up<e
print('PASS q=128 even keeping every row fails: margin>',float(e-up))
print('ALL PURE RATIONAL FINITE WITNESS CERTIFICATES PASSED')
