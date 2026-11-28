#!/usr/bin/env python3
"""Checks gamma/sphere constants for k>=3. Old BLRS global maximum is cited, not re-proved here."""
import math
from fractions import Fraction as F
from scipy.integrate import quad

def e(k):
    return (2.0**(k-1))*math.gamma(k/2)**2/(math.sqrt(math.pi)*math.gamma(k-.5))
assert abs(e(3)-4/3)<1e-14
assert abs(e(4)-64/(15*math.pi))<1e-14
assert abs(e(5)-48/35)<1e-14
for k in range(3,18):
    assert e(k)>1
    if k+2<=17:
        assert abs(e(k+2)/e(k)-k*k/(k*k-.25))<1e-12
    # z=u_1 density C*(1-z²)^((k-3)/2), normalized via gamma
    C=math.gamma(k/2)/(math.sqrt(math.pi)*math.gamma((k-1)/2))
    def rho(z):return C*max(0,1-z*z)**((k-3)/2)
    for t in (.0,.5,1.0,1.5,3.0):
        res=quad(lambda z:rho(z)/math.sqrt(max(1e-300,1+t*t-2*t*z)),
                 -1,1,epsabs=1e-10,limit=250)[0]
        assert res<1+1e-8,(k,t,res)
print('PASS: analytic e_k formula, recursion, k=3..17, radial inverse-chord test')
print('k: e_k',[(k,round(e(k),9)) for k in range(3,9)])
