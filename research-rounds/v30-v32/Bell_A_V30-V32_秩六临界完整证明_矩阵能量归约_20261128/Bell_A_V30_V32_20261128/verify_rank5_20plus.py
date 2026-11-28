#!/usr/bin/env python3
"""New V32 exact exhaustive finite gap cert (170 cases) + analytic n>=190.  No NumPy.
Certified conclusion: Q_real_rank<=5(D_n) < L_1bit(D_n) for ALL n>=20.
Dependency: continuous radial energy upper in V8, signed permutation Bell identity in V4.
"""
import json
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parent
W=json.loads((P/'RANK5_20_189_WITNESSES.json').read_text())
def score1(s,t):
    n=len(s)
    u=sorted(abs(a+b) for a,b in zip(s,t))
    v=sorted(abs(a-b) for a,b in zip(s,t))
    return sum(i*(u[i]+v[i]) for i in range(n))
def score2(s,t):
    return sum(max(abs(s[i]+s[j]),abs(t[i]+t[j]))+max(abs(s[i]-s[j]),abs(t[i]-t[j])) for i in range(len(s)) for j in range(i+1,len(s)))
assert set(map(int,W))==set(range(20,190))
smallest=None
for n in range(20,190):
    d=W[str(n)];s=d['s'];t=d['t']
    assert len(s)==n and len(t)==n
    assert sorted(map(abs,s))==list(range(n)) and sorted(map(abs,t))==list(range(n))
    Lb=score1(s,t);assert Lb==score2(s,t)==d['score']
    margin=2450*Lb-n*(48*n-35)**2
    assert margin==d['gap_num'] and margin>0,(n,margin)
    smallest=min((margin,n),smallest) if smallest is not None else (margin,n)
    if n in (20,21,27,28,29,30,31,32,33,34,35,50,100,150,189):
        print('PASS n=',n,'L_1bit >=',Lb,'rank5 upper=',str(F(n*(48*n-35)**2,2450)),'strict gap=',str(F(margin,2450)))
print('PASS 170 finite integer witnesses n=20..189; smallest positive numerator and its n=',smallest)
# For n>=190 use rigorous n-uniform V8 lower L>= n(n-1)[1+(2sqrt2/3)(n-2)]
e=F(48,35);root2_lower=F(1414213562373,10**12)
assert root2_lower**2<2
c=F(2,3)*root2_lower
a=c-e**2/2
b=1-3*c+e
z=2*c-F(3,2)
F190=a*190**2+b*190+z
Fp190=2*a*190+b
assert a>0 and F190>0 and Fp190>0
print('PASS all n>=190 by upward quadratic F(n) using sqrt2 lower rational bound')
print('   leading coeff a=',a,'F(190)=',F190,'Fprime(190)=',Fp190)
print('THEOREM PROVED: Q_real_rank<=5(D_n) < L_1bit(D_n) for EVERY integer n>=20')
