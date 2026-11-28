#!/usr/bin/env python3
"""V75: exact binary-field / Walsh / rational finite-energy certificates.

No floating-point decisions. For every q=2^r, use the fixed prefix T of size
floor(q/sqrt(1.04)) (chosen by exact rational comparison), not a randomized T.
The asymptotic proof separately uses a random subset existence argument.
"""
from fractions import Fraction as Fr
from math import factorial, isqrt
from collections import Counter
import numpy as np

POLY={3:0x0b,4:0x13,5:0x25,6:0x43,7:0x83,8:0x11b}
SCALE=10**17

def gf_mul(a,b,r):
    q=1<<r;pol=POLY[r];v=0
    while b:
        if b&1:v^=a
        b>>=1;a<<=1
        if a&q:a^=pol
    return v&(q-1)

def cub(x,r):return gf_mul(gf_mul(x,x,r),x,r)

def fwht(vals):
    a=vals.copy().reshape(-1);n=len(a);h=1
    while h<n:
        mat=a.reshape(-1,2*h)
        l=mat[:,:h].copy();rr=mat[:,h:].copy()
        mat[:,:h]=l+rr;mat[:,h:]=l-rr;h*=2
    return a

def floored_sqrt(fr,scale=SCALE):
    assert fr>=0
    n=isqrt((fr.numerator*scale*scale)//fr.denominator)
    # Floor of sqrt(fr) at scale, entirely integer.
    assert Fr(n*n,scale*scale)<=fr
    return Fr(n,scale)

def arctan_interval(inv,terms=14):
    assert terms%2==0
    lo=sum((Fr(1 if i%2==0 else -1, (2*i+1)*inv**(2*i+1)) for i in range(terms)),Fr(0))
    hi=lo+Fr(1,(2*terms+1)*inv**(2*terms+1))
    return lo,hi

A5lo,A5hi=arctan_interval(5)
A239lo,A239hi=arctan_interval(239)
PI_LO=16*A5lo-4*A239hi
PI_HI=16*A5hi-4*A239lo
assert Fr(3)<PI_LO<PI_HI<Fr(22,7)

def e_lower_dim_upper(k):
    if k%2==1:
        m=(k-1)//2
        return Fr((2**(2*m))*factorial(2*m)**3,factorial(m)**2*factorial(4*m))
    m=k//2
    numerator=2**(6*m-3)*factorial(m-1)**2*factorial(2*m-1)
    denominator=factorial(4*m-2)
    return Fr(numerator,denominator)/PI_LO

def subset_dim(q):
    # choose floor(q/sqrt(26/25)); exact integer arithmetic
    d=isqrt((25*q*q)//26)
    assert 26*d*d<=25*q*q and 26*(d+1)**2>25*q*q
    return d

def run(r):
    q=1<<r;N=q*q;d=subset_dim(q)
    graph=np.array([x+(cub(x,r)<<r) for x in range(q)],dtype=np.int64)
    assert len(set(map(int,graph)))==q
    if q<=256:
        sums=set()
        for i in range(q):
            for j in range(i+1,q):
                v=int(graph[i])^int(graph[j]);assert v not in sums
                sums.add(v)
        assert len(sums)==q*(q-1)//2
    full=np.zeros(N,dtype=np.int64);full[graph]=1
    Ffull=fwht(full)
    assert Ffull[0]==q
    assert int(np.max(Ffull[1:]**2))<=4*q

    tab=np.zeros(N,dtype=np.int64);tab[graph[:d]]=1
    F=fwht(tab)
    assert F[0]==d
    assert int(np.sum(F**2))==N*d
    assert int(np.sum(F**4))==N*(3*d*d-2*d)
    cnt=Counter(map(int,F**2))
    E_lo=Fr(0)
    for w2,num in cnt.items():
        inner=floored_sqrt(Fr(d*d-w2,d*d))
        term=floored_sqrt(Fr(1)+inner)
        E_lo+=num*term
    E_lo/=N
    target_hi=e_lower_dim_upper(d-1)
    gap_lo=E_lo-target_hi
    assert gap_lo>0, (r,q,d,float(gap_lo))
    print(f'q={q:<4} d={d:<4} N={N:<6} c=N/d²={N/d**2:.9f} '
          f'max|W_nonzero|={np.max(np.abs(F[1:])):<4} '
          f'certified gap >= {float(gap_lo):.12g}  Walsh classes={len(cnt)}')
    return Fr(gap_lo)

if __name__=='__main__':
    print('Machin rational enclosure: 3.1415926535 < pi < 3.1415926536:',
          PI_LO>Fr(31415926535,10**10),PI_HI<Fr(31415926536,10**10))
    for r in range(3,9):run(r)
    print('V75: ALL EXACT WALSH / MOMENT / ENERGY CERTIFICATES PASSED')
