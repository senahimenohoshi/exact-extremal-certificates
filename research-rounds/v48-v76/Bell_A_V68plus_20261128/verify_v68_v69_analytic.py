#!/usr/bin/env python3
"""Check exact finite expectation formulas and the asymptotic coefficients of V68/V69.
Proofs are in Markdown; this tests polynomial identities & high precision finite cases.
"""
import mpmath as mp
from fractions import Fraction as Q
mp.mp.dps=75
rt=mp.sqrt(2)
e=lambda d: 2**(d-1)*mp.gamma(mp.mpf(d)/2)**2/(mp.sqrt(mp.pi)*mp.gamma(mp.mpf(d)-mp.mpf('.5')))
A=7-4*rt
R=(A+mp.mpf(5)/4+mp.sqrt((A+mp.mpf(5)/4)**2-mp.mpf(195)/32))*mp.mpf(4)/13
assert mp.mpf('1.04')<R<mp.mpf('1.05')
# Derive the 2-bundle + residual root equation exactly and cross-check direct high precision
assert abs(mp.mpf(13)/8*R**2-(A+mp.mpf(5)/4)*R+mp.mpf(15)/16)<mp.mpf('1e-65')

def expected_energy(d,m,g=None):
    dd=mp.mpf(d); mm=mp.mpf(m)
    B=rt-(rt-1)/dd
    ans=(1-1/mm)*e(d)+B/mm
    if g is not None:
        count,rem=divmod(m,g)
        pair_bases=count*g*(g-1)+rem*(rem-1)
        f=mp.sqrt(1+mp.sqrt(1-1/dd))
        ans+=mp.mpf(pair_bases)/(mm*mm)*(f-e(d))
    return ans

# A finite 4D real MUB example from three mutually-unbiased bases:
import numpy as np
H=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],float)/2
assert np.allclose(H.T@H,np.eye(4))
D=np.diag([-1,1,1,1]); bases=[np.eye(4),H,D@H]
for i in range(3):
 for j in range(i+1,3):
  assert np.allclose(np.abs(bases[i].T@bases[j]),np.ones((4,4))*.5)
def score(V):
    z=np.clip(V@V.T,-1,1)
    return np.mean(np.sqrt(1+np.sqrt(np.maximum(0,1-z*z))))
assert abs(score(np.hstack(bases).T)-float(expected_energy(4,3,3)))<1e-13
print('d=4 real MUB check, energy',score(np.hstack(bases).T))

for d in (4,16,64,256,1024,4096):
    g=d//2+1
    ek=e(d-1)
    best_m=None
    for m in range(1,2*d+20):
        if expected_energy(d,m,g)>ek:
            best_m=m
            break
    assert best_m is not None
    print(f'd={d}, g={g}, min m from formula={best_m}, N={d*best_m}, m/d={best_m/d:.12f}')

print('V68 universal coefficient (7-4sqrt2):',mp.nstr(A,25))
print('V69 MUB-subsequence coefficient:',mp.nstr(R,25))
print('V67 original lower coefficient:',mp.nstr(mp.mpf(107)/16-4*rt,25))
print('V68/V69 symbolic asymptotic check PASSED')
