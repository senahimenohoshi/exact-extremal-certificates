#!/usr/bin/env python3
"""V77–V79 deterministic quadratic-Boolean thinning, moments, and exact energy.
All energy comparisons are made with rational lower/upper bounds (no float tests).
Requires only Python stdlib and numpy for fast exact 64-bit Walsh transforms.
"""
from collections import Counter
from fractions import Fraction as Q
from math import factorial, isqrt
import numpy as np

POLY={5:0x25,6:0x43,7:0x83,8:0x11b,9:0x211}
SCALE=10**17

def mul(a,b,r):
    v=0;q=1<<r;f=POLY[r]
    while b:
        if b&1:v^=a
        b>>=1; a<<=1
        if a&q:a^=f
    return v&(q-1)

def power(a,n,r):
    z=1
    while n:
        if n&1:z=mul(z,a,r)
        a=mul(a,a,r);n//=2
    return z

def trace(a,r):
    t=0;x=a
    for _ in range(r):
        t^=x;x=mul(x,x,r)
    assert t in [0,1]
    return t

def fht(A):
    a=np.asarray(A,dtype=np.int64).copy();h=1;n=len(a)
    while h<n:
        block=a.reshape(-1,2*h)
        l=block[:,:h].copy();r=block[:,h:].copy()
        block[:,:h]=l+r;block[:,h:]=l-r;h*=2
    return a

def lower_sqrt(fr):
    n=isqrt(fr.numerator*SCALE*SCALE//fr.denominator)
    assert Q(n*n,SCALE*SCALE)<=fr
    return Q(n,SCALE)

def atn_interval(inv,terms=14):
    assert terms%2==0
    lo=sum((Q((1 if j%2==0 else -1), (2*j+1)*inv**(2*j+1)) for j in range(terms)),Q(0))
    return lo,lo+Q(1,(2*terms+1)*inv**(2*terms+1))

lo5,hi5=atn_interval(5)
lo239,hi239=atn_interval(239)
PI_LOW=16*lo5-4*hi239
assert PI_LOW>Q(31415926535,10**10)

def lower_dim_upper(k):
    # BLRS sphere optimum for k>=3; exact when k odd, rigorous upper when k even.
    assert k>=3
    if k%2:
        m=(k-1)//2
        return Q(2**(2*m)*factorial(2*m)**3,factorial(m)**2*factorial(4*m))
    m=k//2
    return Q(2**(6*m-3)*factorial(m-1)**2*factorial(2*m-1),factorial(4*m-2))/PI_LOW

def energy_lower(w,d):
    N=len(w)
    s=Q(0)
    for w2,mul_count in Counter(map(int,w*w)).items():
        assert w2<=d*d
        inner=lower_sqrt(Q(d*d-w2,d*d))
        s+=mul_count*lower_sqrt(1+inner)
    return s/N

def produce(r,m,s,drop_zero=False):
    assert r in POLY and 0<m<=r and 0<s<2**m
    q=1<<r;N=q*q
    selected=[]
    for x in range(q):
        fifth=power(x,5,r)
        v=sum(trace(mul(1<<j,fifth,r),r)<<j for j in range(m))
        if v<s and (x!=0 or not drop_zero):selected.append(x)
    d=len(selected);assert d>=4
    assert len(set(selected))==d
    y=[x+(power(x,3,r)<<r) for x in selected]
    assert len(set(y))==d
    a=np.zeros(N,dtype=np.int64)
    a[y]=1
    W=fht(a)
    assert int(W[0])==d
    assert int(sum(map(int,W*W)))==N*d
    assert int(sum(map(int,W**4)))==N*(3*d*d-2*d)
    # Verify exact Sidon two-sum injectivity for these tested finite instances.
    sums=set()
    for i in range(d):
        for j in range(i+1,d):
            pair=y[i]^y[j]
            assert pair not in sums
            sums.add(pair)
    if drop_zero:
        assert 0 not in selected
        # No 3 distinct Phi(x) may sum to 0.
        ss=set(y)
        for i in range(d):
            for j in range(i+1,d):
                assert (y[i]^y[j]) not in ss
    # Elementary universal bound on nontrivial x^3 Walsh sums after x^5 trace selector.
    assert int(max(abs(W[1:])))**2<=16*q*(1<<m)
    E=energy_lower(W,d)
    optimum=lower_dim_upper(d-1)
    gap=E-optimum
    assert gap>0
    print(f'r={r}, m={m}, s={s}, drop0={drop_zero}, q={q}, N={N}, d={d}, '
          f'N/d²={N/d**2:.9f}, max|W|={max(abs(W[1:]))}, '
          f'CERTIFIED GAP > {float(gap):.12g}')
    return d,N,gap

if __name__=='__main__':
    cases=[(5,3,7,False),(6,4,15,False),(7,5,31,False),
           (8,6,63,False),(9,6,63,False),
           (8,6,63,True),(9,6,63,True)]
    for params in cases:produce(*params)
    print('ALL INTEGER, RATIONAL AND EXACT FINITE-ENERGY CERTIFICATES PASSED.')
