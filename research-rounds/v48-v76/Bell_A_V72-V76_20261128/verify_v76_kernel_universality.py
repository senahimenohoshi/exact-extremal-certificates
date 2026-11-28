#!/usr/bin/env python3
"""Pure-rational checks for V76's second example (polynomial kernel)."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np
from verify_v75_sidon_walsh import POLY,cub,fwht

def test(r):
    q=1<<r; N=q*q
    d=isqrt(10*q*q//21)
    assert 21*d*d<=10*q*q and 21*(d+1)*(d+1)>10*q*q
    H=np.zeros(N,dtype=np.int64)
    for x in range(d):H[x+(cub(x,r)<<r)]=1
    W=fwht(H)
    assert int(sum(int(v)**2 for v in W))==N*d
    assert int(sum(int(v)**4 for v in W))==N*(3*d*d-2*d)
    M2=Q(1,d)
    M4=Q(3*d*d-2*d,d**4)
    M6=Q(sum(int(v)**6 for v in W),N*d**6)
    E=Q(5)-M2-M4-2*M6
    k=d-1
    Sphere=Q(5)-Q(1,k)-Q(3,k*(k+2))-Q(30,k*(k+2)*(k+4))
    assert E>Sphere
    print(f'kernel 5−x−x²−2x³: q={q} d={d} N={N} c={N/(d*d):.10f} '
          f'rational strictly positive gap={float(E-Sphere):.12g}')

if __name__=='__main__':
    for r in [5,6,7,8]:test(r)
    print('V76 EXACT POLYNOMIAL-KERNEL CHECKS PASSED')
