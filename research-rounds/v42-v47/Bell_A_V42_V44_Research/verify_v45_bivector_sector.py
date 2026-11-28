#!/usr/bin/env python3
"""Exact V45 global pure scalar+bivector sector with a uniform 1/250 gap.
Bernstein positive-coefficient certificates and positive coefficient tail.
"""
import sympy as s
z,t=s.symbols('z t',real=True)
P=36*z**5-105*z**4+72*z**3+14*z**2-14
D=s.Rational(1,250)
R=s.expand(P-105*D*z**3)

def bern(poly,low,high):
 poly=s.Poly(s.expand(poly.subs(z,low+(high-low)*t)),t)
 n=poly.degree()
 assert n==5
 return [s.factor(sum(poly.nth(k)*s.binomial(i,k)/s.binomial(n,k) for k in range(i+1))) for i in range(n+1)]
for low,high in [(s.Integer(1),s.Rational(7,5)),(s.Rational(7,5),s.Rational(29,20))]:
 coeff=bern(R,low,high)
 assert all(p>0 for p in coeff)
 print(f'interval {low} <= z <= {high}: Bernstein coefficients: {coeff}')
tail=s.Poly(s.expand(R.subs(z,s.Rational(29,20)+t)),t).all_coeffs()
assert all(p>0 for p in tail)
print('interval z>=29/20: positive polynomial coefficients [degree 5 ... degree 0]:',tail)
print('PROVEN: for all q >=0, (36+12q)/35 - sqrt(1+q) + 2q/(15*(1+q)^(3/2)) >= 1/250')
print('COROLLARY: for Hermitian X=bI+Gamma(v)+bivector B with |v|<=1/250, tangent bound is globally valid.')
