#!/usr/bin/env python3
"""Pure-rational certificates for sharp 65/66 full-real-MUB family threshold.
Uses classical existence of d/2+1 real MUBs for d=4^r as geometric input.
"""
from fractions import Fraction as Q
from math import isqrt

def atan_bounds(n,K):
    terms=[Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(2*K+2)]
    even=sum(terms[:2*K+1]); odd=even+terms[2*K+1]
    assert odd<even
    return odd,even

a5,b5=atan_bounds(5,25)
a239,b239=atan_bounds(239,25)
pi_lo=16*a5-4*b239;pi_hi=16*b5-4*a239
assert pi_lo>3 and pi_hi<Q(22,7)
scale=10**30
sq_low=lambda x:Q(isqrt((x.numerator*scale**2)//x.denominator),scale)
root2lo=sq_low(Q(2));root2hi=root2lo+Q(1,scale)
assert root2lo*root2lo<=2<root2hi*root2hi

def e_odd(k):
    assert k%2==1 and k>=1
    a=Q(1)
    for j in range(1,k,2): a*=Q(4*j*j,4*j*j-1)
    return a

def e_even_bounds(k):
    assert k%2==0 and k>=2
    a=Q(4)
    for j in range(2,k,2):a*=Q(4*j*j,4*j*j-1)
    return a/pi_hi,a/pi_lo

def same_mub_energy_lower(m):
    b=m//2+1;L=b*m
    f1=sq_low(Q(1)+sq_low(Q(m-1,m)))
    numer=L+b*m*(m-1)*root2lo+b*(b-1)*m*m*f1
    return numer/Q(L*L)

m=1024;t=66
elow,ehi=e_even_bounds(m)
same_lower=same_mub_energy_lower(m)
E_lower=(root2lo+Q(t-1,t)*elow+same_lower/t)/2
reference=e_odd(2*m-1)
assert E_lower>reference
print('PASS expected random-orientation energy at m=1024, t=66 > e_2047')
print('Total ambient dimension d=2048, direction count N=',t*m*(m+2))
print('Certified positive expectation margin:',float(E_lower-reference))
print('Thus there EXISTS a finite 66-MUB-copy orientation with strict separation')

# All sufficiently large m: elementary effective inequalities.
# Define A= sqrt2/8, B=5sqrt2/128, H=107sqrt2/128-1.
# d_t=(A-3B)/4 - H/t; FminusE >= d_t /m^2 - [H(15-14/t)/2]/m^3.
t=66
Hhi=107*root2hi/Q(128)-1
lowdelta=(256-181*root2hi)/Q(16896)
assert lowdelta>0
assert lowdelta>Hhi*(15-Q(14,t))/(2*2**20)
print('PASS: t=66 separates for ALL m>=2^20 with full real MUBs (m=4^r), analytic bound')

# t<=65 universal two-subspace obstruction via V89:
# E <= sqrt2-c(m)/2-H/[t*m*(m+2)]
# E_ref >= B_{2m-1}-15H/[(2m-1)(2m+1)(2m+3)]
# Difference <= delta_t/m^2 + [A/4+13B/4 +2H/t+15H/6]/m^3, m>=2.
Ahi=root2hi/Q(8);Bhi=5*root2hi/Q(128)
Hlo=107*root2lo/Q(128)-1
# coefficient delta_65 = sqrt2/512 -H/65, decreasing in sqrt2;
upper_delta65=root2lo/Q(512)-Hlo/65
assert upper_delta65<0
C=Ahi/Q(4)+13*Bhi/Q(4)+2*Hhi/65+15*Hhi/6
assert upper_delta65+C/Q(2**16)<0
print('PASS: for m>=2^16 and t<=65, universal V89 block bound lies strictly below e_{2m-1}')
print('EXACT sign of t=66 asymptotic coefficient follows 256^2-2*181^2=14>0')
assert 256**2-2*181**2==14
print('PASS all rational certificates')
