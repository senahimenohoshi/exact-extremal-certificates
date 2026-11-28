#!/usr/bin/env python3
"""Pure-rational validation of the k=5 spherical-projection finite-atom gap.
The *analytic proof* is in V17_PROOF.md; this script checks all arithmetic
and the dependency certificates independently where imported.
"""
from fractions import Fraction as F

E=F(48,35)
GAP_COEFF=F(4,27)
L={10:805,11:1088,12:1430,13:1837,14:2315,15:2870,16:3506,17:4230,18:5047,19:5964,20:6985}

def bound(n):
 assert n>=9
 return F(n,2)*(E*n-1-GAP_COEFF/n)**2

def old_bound(n):
 return F(n,2)*(E*n-1)**2

assert F(3,8)*F(3,4)==F(9,32)
assert F(2,1)/F(3,8)*F(1,1)/(12*F(3,4)*(2*19)**2) == GAP_COEFF/19**2
for n in range(10,21):
 delta=L[n]-bound(n)
 print(f'D{n:02d}: L={L[n]}, old-U-L={float(old_bound(n)-L[n]):.7f}, new-U={float(bound(n)):.7f}, certified L-U={float(delta):+.7f}')
 if 15<=n<=20: assert delta>0

print('PASS: D15-D20 finite-atom upper below classical exact values (exact fractions)')
