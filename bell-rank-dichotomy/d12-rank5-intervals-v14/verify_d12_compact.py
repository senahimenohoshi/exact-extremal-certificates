#!/usr/bin/env python3
"""V14: compact 17-interval all-rational certificate for D12 Schmidt<=3.

Proof is in V14_D12_rank5_note.tex. No stochastic optimization and no floating
point calculations are used to decide inequalities.
"""
from fractions import Fraction as F
from math import isqrt

# Exact upper rational for sqrt(x), rounded upwards to 10^-9.
def upper_sqrt(x, scale=10**9):
    x = F(x); assert x >= 0
    z = isqrt(x.numerator * scale * scale // x.denominator)
    if z*z*x.denominator < x.numerator*scale*scale: z+=1
    ans = F(z, scale)
    assert ans*ans >= x
    return ans

n = 12
c = F(1,5) - F(1,n)
T = F(9,20)

# Boundary sequence discovered by greedy interval search; it is static data.
B = [F(0), F(48,10000), F(81,10000), F(109,10000),
 F(134,10000), F(159,10000), F(185,10000), F(213,10000),
 F(246,10000), F(286,10000), F(337,10000), F(407,10000),
 F(511,10000), F(678,10000), F(978,10000), F(1598,10000),
 F(3438,10000), F(11,12)]

def numerator(v):
    return F(n-2,4)*v + max(F(0),c-v)/2

def interval_lower(l,r):
    A = F(2,n) + upper_sqrt(F(2*(n-2),n)*r)
    return numerator(l)/(A*upper_sqrt(A))

assert B[0]==0 and B[-1]==F(n-1,n)
assert all(B[i]<B[i+1] for i in range(len(B)-1))
assert len(B)==18
bounds=[]
for k,(l,r) in enumerate(zip(B,B[1:]),1):
    b=interval_lower(l,r)
    assert b>T, (k,l,r,b)
    bounds.append(b)

# Verify (11 sqrt(24)-9/20)^2 < 2860 without square roots.
# 2904+81/400 - 2860 < (99/10)*sqrt(24).
left=F(44)+F(81,400)
right_sq=F(99,10)**2*24
assert 0<left and left**2 < right_sq

# Check classical bound using n=12 explicit signed permutation and grid certificate.
w = (-1,-6,-10,-3,-11,-8,9,7,4,-5,0,2)
assert len(w)==n and sorted(map(abs,w))==list(range(n))
W = sum(max(i+j, abs(w[i]+w[j]))+max(j-i,abs(w[i]-w[j]))
        for i in range(n) for j in range(i+1,n))
assert W==1430
N = n*(n-1)*(2*n-1)//6
a,b=5,7
D=sum(min((b*j)%a,(-b*j)%a)**2 for j in range(n))
U=((2*a*a+b*b)*N-D)//(a*b)
assert U==1430

print('PASS: 17 rational intervals cover [0,11/12] with g12(v)>9/20')
print('Smallest certified interval lower bound:',str(min(bounds)))
print('PASS: certified Q_D12(Schmidt <=3) <= 0.5*(11*sqrt(24)-9/20)^2 < 1430')
print('PASS: exact one-bit classical value L_D12=1430 (witness and lattice upper)')
