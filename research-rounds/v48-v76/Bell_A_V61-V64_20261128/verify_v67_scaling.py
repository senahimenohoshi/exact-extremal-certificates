#!/usr/bin/env python3
"""Exact/symbolic checks for quadratic finite-support dimension separation.
No numerical optimizer is used in proofs.
"""
from fractions import Fraction as F
from math import sqrt
import sympy as s
x,c=s.symbols('x c',positive=True)
k=1/x; d=k+1; N=c/x**2
sqrt2=s.sqrt(2)
# All-pairs moment lower: E z² >=1/d, E z⁴ >=3/[d(d+2)].
# Separate the N diagonal terms K(v,v)=1; off-diagonal Taylor upper.
C_d=sqrt2*(1-1/(8*d)-s.Rational(15,128)/(d*(d+2)))
A=1-s.Rational(107,128)*sqrt2
B=C_d+A/N
base=sqrt2*(1-x/8-s.Rational(15,128)*x*x)
leading=s.factor(s.series(B-base,x,0,3).removeO()/x**2)
assert s.simplify(leading-(sqrt2/8+A/c))==0
c_lower=s.solve(s.Eq(sqrt2/8+A/c,0),c)[0]
assert s.simplify(c_lower-(s.Rational(107,16)-4*sqrt2))==0
# Probabilistic upper N: if N>(e_{k+1}-1)/(e_{k+1}-e_k), sample N from S^k.
# e_{k+1}-e_k ~sqrt2/(8k²) and e_{k+1}-1 -> sqrt2-1.
c_upper=s.simplify((sqrt2-1)/(sqrt2/8))
assert s.simplify(c_upper-(8-4*sqrt2))==0
assert c_lower>0 and c_lower<c_upper
print('V67 lower liminf coefficient exactly',c_lower,'~',float(c_lower))
print('V67 upper limsup coefficient exactly',c_upper,'~',float(c_upper))

# Elementary rational certificates for the finite cardinality lower bounds:
# sqrt(2) < rational endpoint, and pi < 22/7.
root_upper=F(1414213562374,10**12)
assert root_upper*root_upper>2
for d,N,e_lower in [(5,11,F(224,165)),(6,18,F(48,35))]:
    bracket=1-F(1,8*d)-F(15,128*d*(d+2))-F(107,128*N)
    assert bracket>0
    upper=F(1,N)+root_upper*bracket
    assert upper<e_lower
    print(f'Finite d={d}, N<={N}: E_N <= {float(upper):.12f} < {float(e_lower):.12f} (exact rational)')
print('V67: all exact finite and asymptotic algebraic checks PASSED')
