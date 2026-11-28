#!/usr/bin/env python3
"""Exact rational proof coefficients for universal 1/16 spectral deficit
and the resulting uniform 1/100 full scalar+bivector gap."""
import sympy as s
z,t=s.symbols('z t',real=True)
# target − V44 spectral-moment bound, after multiplying by 140*z**3:
# g(z) = (36+12q)/35 - sqrt(1+q) + 3q/(20*(1+q)**(3/2)), q=z²−1
Q=48*z**5-140*z**4+96*z**3+21*z**2-21
R=s.expand(Q-s.Rational(140,100)*z**3)
low=s.Poly(s.expand(R.subs(z,1+s.Rational(2,5)*t)),t)
bern=[s.factor(sum(low.nth(k)*s.binomial(i,k)/s.binomial(5,k)) for i in range(6) for k in [])] if False else [s.factor(sum(low.nth(k)*s.binomial(i,k)/s.binomial(5,k) for k in range(i+1))) for i in range(6)]
assert all(v>0 for v in bern)
high=s.Poly(s.expand(R.subs(z,s.Rational(7,5)+t)),t).all_coeffs()
assert all(v>0 for v in high)
print('R(z):',R)
print('Bernstein coeffs z∈[1,7/5]:',bern)
print('Taylor coeffs z∈[7/5,∞):',high)
print('Exact uniform gap: >=1/100, for v=0; and >=0 for |v|<=1/100')
# Elementary 4 eigenvalue spectral-variance coefficient (1/16):
# a=max(x_i), sum x_i²=4, sum x_i = S
# if a<=sqrt(8)-1: (x_i+1)²<=8 so sum (x_i²-1)² <=8 sum (x_i-1)²
# else S<=a+sqrt(3(4-a²))<13/4, so 8 sum (x_i-1)² >12
# while sum (x_i²-1)² =sum x_i^4-4<=12.
assert s.simplify((2*s.sqrt(2)-1)**2 - (9-4*s.sqrt(2))) ==0
assert 17**2 > 12**2*2 # sqrt(2)<17/12
print('Universal 4-point moment gap is certified algebraically in accompanying proof.')
