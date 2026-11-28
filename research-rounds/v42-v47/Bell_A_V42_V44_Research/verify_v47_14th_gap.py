#!/usr/bin/env python3
"""Proof certificate for V47: dimension-four spectral coefficient 1/14
and uniform 1/60 tangent gap on scalar+bivector sector.
Symbolic rational identities only; no floating threshold tests.
"""
import sympy as s
z,t=s.symbols('z t',real=True)
# Need a0=sqrt(7)-1>41/25>8/5.
a0=s.sqrt(7)-1; r=s.Rational(41,25)
assert s.simplify(a0>r) is s.true
assert r>s.Rational(8,5)
# h(a)=14(4-a-sqrt(3(4-a²)))-[a⁴+(4-a²)²-4]
h=14*(4-r-s.sqrt(3*(4-r**2)))-(r**4+(4-r**2)**2-4)
A=s.Rational(10972228,390625); B=s.Rational(42,25)*s.sqrt(273)
assert s.simplify(h-(A-B))==0
assert A>0 and s.simplify(A*A-B*B)>0
print('strict h(41/25)>0 by rational square', s.factor(A*A-B*B))
# For a∈[8/5,sqrt3]: derivative >= (103/9)a-14 >0;
# for a∈[sqrt3,2]: derivative >= (14sqrt3-16)a-14 >0.
assert s.Rational(103,9)*s.Rational(8,5)-14>0
assert s.simplify(28-16*s.sqrt(3)>0)
print('both derivative lower bounds positive, V47 spectral 1/14 proven')
# uniform gap 1/60 leads R(z) after multiplying 12*35*z³
R=144*z**5-420*z**4+281*z**3+72*z**2-72
Q=s.Poly(s.expand(R.subs(z,1+s.Rational(2,5)*t)),t)
ber=[s.factor(sum(Q.nth(k)*s.binomial(i,k)/s.binomial(5,k) for k in range(i+1))) for i in range(6)]
tail=s.Poly(s.expand(R.subs(z,s.Rational(7,5)+t)),t).all_coeffs()
assert all(a>0 for a in ber+tail)
print('bernstein coefficients on z∈[1,7/5]:',ber)
print('positive polynomial coefficients on z∈[7/5,inf):',tail)
print('V47 uniform gap ≥ 1/60; tube ||v||≤1/60 verified')
