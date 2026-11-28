#!/usr/bin/env python3
"""V10 standard-library exact certificate: D_n Bell rank-5 impossibility for all n>=20.

Analytic prerequisite: Q_{n,5} <= U5(n)=n(48n-35)^2/2450, proven in V8.
This program independently proves a constructive L_n > U5(n) for all n>=20.
It uses 18 explicit n=20..37 signed permutations, one n=31 seed for all
n=38..61, and 31 Jensen/affine cubic certificates for n>=62.
No random generation, float arithmetic, optimization or finite scan of n>=62.
"""
from pathlib import Path
import json
from fractions import Fraction
from math import comb

BASE=Path(__file__).resolve().parent
DATA=json.loads((BASE/'v10_small_seeds.json').read_text())
SMALL={int(n):v for n,v in DATA['small'].items()}
SEED=DATA['D31']
B=len(SEED)
assert B==31
assert sorted(map(abs,SEED))==list(range(B))

def W(t):
    n=len(t)
    return sum(max(i+j,abs(t[i]+t[j]))+max(j-i,abs(t[i]-t[j]))
               for i in range(n) for j in range(i+1,n))

def inflation_data(m,s):
    assert m>=1 and 0<=s<B
    ex=[int(i>=B-s) for i in range(B)]
    cnt=[m+v for v in ex]
    xp=[];p=0
    for i in range(B):xp.append(p);p+=cnt[i]
    yp=[0]*B;p=0
    for i in sorted(range(B),key=lambda j:abs(SEED[j])):
        yp[i]=p;p+=cnt[i]
    return cnt,xp,yp

def inflate(m,s):
    cnt,xp,yp=inflation_data(m,s)
    out=[]
    for i in range(B):
        sign=1 if SEED[i]>=0 else -1
        out.extend(sign*j for j in range(yp[i],yp[i]+cnt[i]))
    assert len(out)==B*m+s and sorted(map(abs,out))==list(range(B*m+s))
    return out

def branch_selection(s,anchor=3):
    c,x,y=inflation_data(anchor,s)
    X=[2*x[i]+c[i]-1 for i in range(B)]
    Y=[(1 if SEED[i]>=0 else -1)*(2*y[i]+c[i]-1) for i in range(B)]
    # j_i: 0 means source start, 1 means target absolute-rank start.
    within=[0 if x[i]>=y[i] else 1 for i in range(B)]
    between={}
    for i in range(B):
        for j in range(i+1,B):
            f1=(X[i]+X[j],Y[i]+Y[j],-Y[i]-Y[j])
            f2=(X[j]-X[i],Y[i]-Y[j],-Y[i]+Y[j])
            between[i,j]=(f1.index(max(f1)),f2.index(max(f2)))
    return within,between

def twice_jensen_lower(m,s,choices):
    """Twice a Jensen lower bound on exact deterministic score W.

    Fixed affine branches are selected at m=3; a selected affine branch
    is never greater than its maximum, for any m>=1. The within-block
    sum is exact except that max(start_x,start_abs_rank) is replaced by
    a fixed valid branch. Thus this returns 2*lower_bound(W) in Z.
    """
    cnt,xp,yp=inflation_data(m,s)
    within,between=choices
    X=[2*xp[i]+cnt[i]-1 for i in range(B)]
    Y=[(1 if SEED[i]>=0 else -1)*(2*yp[i]+cnt[i]-1) for i in range(B)]
    out=0
    for i in range(B):
        c=cnt[i]
        start=xp[i] if within[i]==0 else yp[i]
        # Exact within-block contribution: c(c-1)*max(starts)
        #     + c(c-1)(2c-1)/3.
        out+=2*c*(c-1)*start+2*c*(c-1)*(2*c-1)//3
    for i in range(B):
        for j in range(i+1,B):
            a=(X[i]+X[j], Y[i]+Y[j], -Y[i]-Y[j])
            b=(X[j]-X[i], Y[i]-Y[j], -Y[i]+Y[j])
            i1,i2=between[i,j]
            out+=cnt[i]*cnt[j]*(a[i1]+b[i2])
    return out

def P(m,s,choices):
    n=B*m+s
    # P=2450*(twice_W/2) - n(48n-35)^2.
    return 1225*twice_jensen_lower(m,s,choices)-n*(48*n-35)**2

def differences(values):
    a=list(values);out=[]
    for k in range(4):
        out.append(a[0])
        a=[a[j+1]-a[j] for j in range(len(a)-1)]
    return out

def validate():
    assert set(SMALL)==set(range(20,38))
    finite=[]
    for n in range(20,38):
        t=SMALL[n]
        assert len(t)==n and sorted(map(abs,t))==list(range(n))
        w=W(t)
        margin=2450*w-n*(48*n-35)**2
        assert margin>0,(n,margin)
        finite.append((margin,n))
    assert SMALL[31]==SEED
    for n in range(38,62):
        t=inflate(1,n-31)
        w=W(t)
        margin=2450*w-n*(48*n-35)**2
        assert margin>0,(n,margin)
        finite.append((margin,n))

    cert=[]
    for s in range(31):
        c=branch_selection(s,anchor=3)
        values=[P(m,s,c) for m in (2,3,4,5)]
        d=differences(values)
        assert all(v>0 for v in d),(s,d)
        # Cross-check exact Jensen and polynomial for representative m values.
        for m in (2,3,4,5,6,8):
            val=P(m,s,c)
            u=m-2
            predicted=sum(d[k]*comb(u,k) for k in range(4))
            assert val==predicted,(s,m,val,predicted)
            assert 2*W(inflate(m,s))>=twice_jensen_lower(m,s,c)
        cert.append({'s':s,'delta_coeffs':d})

    minfinite=min(finite)
    assert minfinite==(750,20)
    assert min(row['delta_coeffs'][0] for row in cert)>750
    print('PASS 18 explicit small signed permutations n=20..37.')
    print('PASS one D31 seed, last-block inflation, n=38..61.')
    print('PASS 31 cubic Jensen polynomials; each has 4 positive forward differences.')
    print('PASS integer-degree-3 Newton identity for m=2..8, all residues.')
    print('PROVED: for every n>=20, L_n > U5(n) >= Q_{n,5}.')
    print('Uniform certified margin: L_n-Q_{n,5} >=15/49 (stronger may hold).')
    print('Minimum (over 31 residues) Newton differences:',
          [min(row['delta_coeffs'][k] for row in cert) for k in range(4)])
    (BASE/'newton_certificates.json').write_text(json.dumps(cert,indent=2)+'\n')
    return cert

if __name__=='__main__':validate()
