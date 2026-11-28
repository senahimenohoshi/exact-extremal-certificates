#!/usr/bin/env python3
"""Independent one-variable exact optimization for the sphere+chirality family."""
import sympy as s
from scipy.special import gammaln
from math import exp,log,pi,sqrt
z,e=s.symbols('z e',real=True)
a=s.sqrt(2)
f=s.expand((1-z)**2*e+2*z*(1-z)*a+z**2)
eps_star=s.simplify((a-e)/(2*a-1-e))
opt=s.simplify(f.subs(z,eps_star))
assert s.simplify(opt-e-(a-e)**2/(2*a-1-e))==0
assert s.simplify(s.diff(f,z).subs(z,eps_star))==0
assert s.simplify(s.diff(f,z,2)+2*(2*a-1-e))==0
for k in [3,4,5,6,8,10,20,100]:
    ek=exp((k-1)*log(2)+2*gammaln(k/2)-0.5*log(pi)-gammaln(k-0.5))
    eps=(sqrt(2)-ek)/(2*sqrt(2)-1-ek)
    gain=(sqrt(2)-ek)**2/(2*sqrt(2)-1-ek)
    assert 0<eps<1 and gain>0
    print(f'k={k:3} e_k={ek:.10f} eps*={eps:.10f} deltaE*={gain:.12f}')
print('V64 exact quadratic optimization verified')
