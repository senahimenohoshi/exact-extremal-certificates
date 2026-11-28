#!/usr/bin/env python3
"""Exact rational validation of the V80 effective deterministic sharp-liminf theorem.

No finite-field enumeration is needed for huge r. The verified implication
comes from a uniform Walsh (dyadic-cube) bound and Sidon moment identities.
Everything compared for certificates is Fraction/integer arithmetic.
"""
from fractions import Fraction as Q
from math import isqrt


def below_alpha0(n,den):
    """Return n/den < (107/16-4sqrt(2))**(-1/2) by exact comparison."""
    if n==0:
        return True
    threshold=Q(107,16)-Q(den*den,n*n)
    if threshold<=0:
        return True
    return threshold*threshold < 32 # (4sqrt2)**2


def exact_s(m):
    den=1<<m
    lo,hi=0,den
    while lo+1<hi:
        mid=(lo+hi)//2
        if below_alpha0(mid,den):lo=mid
        else:hi=mid
    assert below_alpha0(lo,den)
    assert not below_alpha0(lo+1,den)
    return lo-1


def c0_upper(places=80):
    scale=10**places
    sqrt2_lower=Q(isqrt(2*scale*scale),scale)
    return Q(107,16)-4*sqrt2_lower


def ceil_sqrt(x):
    v=isqrt(x)
    return v+(v*v<x)


def certified(r,verbose=True):
    assert r>=50
    m=r//2-(r-1).bit_length()-10 # ceil(log2(r)) == bit_length(r-1)
    assert m>=9
    q=1<<r
    s=exact_s(m)
    alpha=Q(s,1<<m)
    eps=4*m*ceil_sqrt(q)
    dlo=alpha*q-eps
    dhi=alpha*q+eps
    assert dlo>Q(9,10)*q
    # The true d=|T_q| lies in [dlo,dhi].
    cb=c0_upper(max(80,r//2+30))
    rhs=cb*((dhi/Q(q))**2 + Q(48*m*m*q,1)/dlo**2)
    assert rhs<1, (r,'energy certificate failed',rhs)
    # It is also verified that N/(d-1)^2 is strictly above c0 and within
    # 25,000*r/sqrt(q) using rational inequalities for the unknown d.
    assert below_alpha0(s+1,1<<m) is True
    assert below_alpha0(s+2,1<<m) is False
    assert dhi* dhi * cb < q*q # actual density is below alpha0
    rate_upper=Q(q*q,1)/(dlo-1)**2
    assert rate_upper-cb < Q(25000*r, isqrt(q))
    if verbose:
        print('r=',r,'m=',m,'s=',s,'density=',float(alpha),
              'energy_rhs_upper=',float(rhs),
              'positive_margin_lower=',float(1-rhs),
              'ratio_excess_upper=',float(rate_upper-cb))
    return (r,m,s,dlo,dhi,rhs)


if __name__=='__main__':
    for r in [50,51,52,55,60,70,80,100,140,200,300,500,1000]:
        certified(r)
    # Independent exact Walsh algebra L1 certificate for prefix selectors.
    from itertools import product
    for m in range(2,10):
        s=(1<<(m-1))+max(0,(1<<(m-2))-1)
        h=[1 if x<s else 0 for x in range(1<<m)]
        w=[]
        for lam in range(1<<m):
            v=sum((-1)**((x&lam).bit_count()%2)*h[x] for x in range(1<<m))
            w.append(v)
        l1=Q(sum(abs(v) for v in w),1<<m)
        assert l1<=s.bit_count()<=m
        print('prefix m=',m,'s=',s,'Walsh L1=',l1)
    print('V80 EFFECTIVE RATIONAL CERTIFICATES PASSED')
