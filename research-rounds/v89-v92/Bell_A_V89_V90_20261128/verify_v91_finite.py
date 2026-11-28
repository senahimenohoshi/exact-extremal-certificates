#!/usr/bin/env python3
"""Pure rational certificate excluding all nontrivial complementary subspace splits
for the 12-point rank-5 and 19/20-point rank-6 critical configurations.
"""
from fractions import Fraction as F
from math import isqrt

def sqrt2_interval(den=10**22):
    n=isqrt(2*den*den)
    return F(n,den),F(n+1,den)

def atan_interval(x: F, n=18):
    sm=F(0)
    for j in range(n): sm+=(-1)**j*x**(2*j+1)/(2*j+1)
    rem=x**(2*n+1)/(2*n+1)
    if n%2==0:
        return sm,sm+rem
    return sm-rem,sm

def pi_interval():
    aL,aU=atan_interval(F(1,5))
    bL,bU=atan_interval(F(1,239))
    return 16*aL-4*bU,16*aU-4*bL

rtL,rtU=sqrt2_interval()
piL,piU=pi_interval()
assert rtL*rtL<2<rtU*rtU
assert F(314159,100000)<piL<piU<F(314160,100000)

def energy_upper_rational(dims,N):
    # C(j)=sqrt2 * c(j), c(j) rational
    cs=[F(16*j+47,128*j*(j+2)) for j in dims]
    coeff=F(1)-F(1,1)/sum((1/c for c in cs),F(0))-F(107,128*N)
    return rtU*coeff+F(1,N)

checks=[]
for d,N in [(5,12),(6,19),(6,20)]:
    ref=F(64,15)/piU if d==5 else F(48,35)
    for j in range(1,d//2+1):
        U=energy_upper_rational([j,d-j],N)
        gap=ref-U
        assert gap>0,(d,N,j,float(gap))
        checks.append((d,N,j,d-j,float(gap)))
        print('CERTIFIED NO-GO: total d=',d,'N=',N,'dims=',(j,d-j),'reference-upper gap >',float(gap))
# 13-point rank-5 (2,3) also excluded; do not claim (1,4) excluded.
assert F(64,15)/piU > energy_upper_rational([2,3],13)
print('BONUS d5,N13 subspaces (2,3) excluded')
print('All finite low-dimensional complementary-split certificates PASS')
