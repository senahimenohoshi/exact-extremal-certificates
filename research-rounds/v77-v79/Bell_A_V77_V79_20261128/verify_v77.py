#!/usr/bin/env python3
"""Deterministic dyadic-density subgraphs of Gold (x,x^3) over GF(2^r).
Only standard library, numpy; exact integer identities.
"""
import numpy as np
from collections import Counter
from math import isqrt

POLY={3:0x0b,4:0x13,5:0x25,6:0x43,7:0x83,8:0x11b,9:0x211,10:0x409}

def mul(a,b,r):
    mask=(1<<r)-1
    v=0
    while b:
        if b&1:v^=a
        b>>=1;a<<=1
        if a&(1<<r):a^=POLY[r]
    return v&mask

def power(a,n,r):
    z=1
    while n:
        if n&1:z=mul(z,a,r)
        a=mul(a,a,r);n//=2
    return z

def trace(a,r):
    w=a;z=0
    for _ in range(r):
        z^=w;w=mul(w,w,r)
    assert z in (0,1)
    return z

def fwht(a):
    a=np.array(a,dtype=np.int64).copy();n=len(a);h=1
    while h<n:
        b=a.reshape(-1,2*h);l=b[:,:h].copy();rr=b[:,h:].copy();b[:,:h]=l+rr;b[:,h:]=l-rr;h*=2
    return a

def check(r,m,s):
    q=1<<r;N=q*q
    assert 0<s<(1<<m) and m<=r
    cubs=np.array([power(x,3,r) for x in range(q)],dtype=np.int64)
    fifths=[power(x,5,r) for x in range(q)]
    T=[]
    for x in range(q):
        mask=sum(trace(mul(1<<i,fifths[x],r),r)<<i for i in range(m))
        if mask<s:T.append(x)
    d=len(T)
    assert d>0
    tab=np.zeros(N,dtype=np.int64)
    tab[np.array([x+(int(cubs[x])<<r) for x in T],dtype=int)]=1
    F=fwht(tab)
    assert F[0]==d
    assert sum(map(int,F**2))==N*d
    assert sum(map(int,F**4))==N*(3*d*d-2*d)
    full=np.zeros(N,dtype=np.int64)
    full[[x+(int(cubs[x])<<r) for x in range(q)]]=1
    Ffull=fwht(full)
    assert int(max(abs(Ffull[1:])))**2 <=4*q
    # finite exact character bound for selector of m trace bits from x^5
    limit=4*(2**(m/2))*q**.5
    assert max(abs(F[1:]))<=limit+1e-8
    print(f'q={q:3d} m={m:1d} s={s:3d} alpha={s/(1<<m):.7f} d={d:3d} N={N:5d} N/d²={N/d**2:.9f} max-off-W={max(abs(F[1:])):3d} universal-bound={limit:.1f}')
    return T,F

if __name__=='__main__':
    for args in [(5,3,7),(6,4,15),(7,5,31),(8,6,63),(8,5,31),(8,4,15),(8,3,7)]:
        check(*args)
    print('All exact Sidon, 2nd/4th moment and Walsh bound checks passed.')
