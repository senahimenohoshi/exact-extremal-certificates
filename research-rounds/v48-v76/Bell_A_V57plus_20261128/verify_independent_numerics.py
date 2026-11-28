#!/usr/bin/env python3
"""Independent numerical sanity checks: Gaussian sphere quadrature, not part of proof."""
import math
from scipy.special import roots_jacobi, beta
import numpy as np

def sphere_scalar(k,a,order=320):
 z,w=roots_jacobi(order,(k-3)/2,(k-3)/2)
 w=w/w.sum()
 e=2*beta(k/2,(k-1)/2)/beta((k-1)/2,(k-1)/2)
 U=float(np.dot(w,np.sqrt(2-2*z+a*a)))
 F=U-e*(1+a*a/4)
 return e,U,F
for k in (4,6,8,10):
 a=1/(4*k)
 e,U,F=sphere_scalar(k,a)
 certified=9/(3136*k**3)
 print('k=%d a=%.12f e=%.12f U=%.12f F=%.12e cert_lower=%.12e ratio=%.1f'%(k,a,e,U,F,certified,F/certified))
 assert F>certified

# k5 radial Gamma direction, using known exact radial chord potential V(h)
from fractions import Fraction
s=.01
V=lambda h: h+2/(5*h)-1/(35*h**3)
e=48/35
F=lambda h:V(h)-e*(3+h*h)/4
rad=(F(1+s)-2*F(1)+F(1-s))/(s*s)
# h=1-s branch needs inner expression
V_inner=lambda h:1+2*h*h/5-h**4/35
F_inner=lambda h:V_inner(h)-e*(3+h*h)/4
rad=(F(1+s)-2*F(1)+F_inner(1-s))/(s*s)
print('k=5 radial Hess finite difference:',rad, 'exact',-8/35)
assert abs(rad+8/35)<1e-4
print('INDEPENDENT NUMERIC CROSSCHECKS PASSED (not a rigorous certificate)')
