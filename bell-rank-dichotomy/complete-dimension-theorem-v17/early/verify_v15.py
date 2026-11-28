#!/usr/bin/env python3
"""V15: rational certificates for D13 and D14 rank-5/qutrit bounds.
Only Python standard library; all certificate comparisons are exact.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json, sys

SCALE=10**9

def sqrt_upper(x):
    x=F(x)
    assert x>=0
    z=isqrt(x.numerator*SCALE*SCALE//x.denominator)
    if z*z*x.denominator<x.numerator*SCALE*SCALE: z+=1
    ans=F(z,SCALE)
    assert ans*ans>=x
    return ans

def deficit_lower(n,l,r):
    """A rigorous *lower* interval bound on the strengthened deficit g_n(v)."""
    mu=F(2,n)
    su_mu=sqrt_upper(mu)
    A_up=mu+sqrt_upper(F(2*(n-2),n)*r)
    su_A=sqrt_upper(A_up)
    j=F(n-2)*l/(su_mu*(su_A+su_mu)**2)
    w=max(F(0),F(1,5)-F(1,n)-r)/(2*A_up*su_A)
    return j+w

def make_intervals(n,target):
    todo=[(F(0),F(n-1,n),0)]
    passed=[]
    tries=0
    while todo:
        l,r,depth=todo.pop()
        tries+=1
        val=deficit_lower(n,l,r)
        if val>target:
            passed.append((l,r,val,depth))
        else:
            if depth>=30: raise RuntimeError(f'Unproven interval n={n}, [{l},{r}]')
            mid=(l+r)/2
            todo.extend([(l,mid,depth+1),(mid,r,depth+1)])
        if tries>500000: raise RuntimeError('Too many intervals')
    passed.sort(key=lambda x:x[0])
    assert passed[0][0]==0 and passed[-1][1]==F(n-1,n)
    assert all(b[1]==a[0] for b,a in zip(passed,passed[1:]))
    assert all(v>target for l,r,v,depth in passed)
    return passed,tries

# Check the square-root comparison without floating point:
# (base-T)^2/2 < L, base=(n-1)*sqrt(2n).
def check_quantum_bound(n,T,L):
    X=F((n-1)**2*2*n)+T*T-F(2*L)
    # LHS: (base-T)^2 <2L => 2*T*base > X
    if X>0:
        assert F(4)*T*T*(n-1)**2*2*n>X*X
    return True

def classic(n,L):
    # Independently check the complete signed-permutation lower witness,
    # and the rational lattice upper certificate, copied from the V1 record.
    import importlib.util
    src=Path(__file__).with_name('verify_dn_dependency.py')
    spec=importlib.util.spec_from_file_location('historical_dn',src)
    hist=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hist)
    w=hist.WITNESSES[n]
    assert hist.bell_score(w)==L
    a,b=hist.RATIONAL[n]
    U,_,_=hist.cert_bound(n,a,b)
    assert U==L
    return {'witness':list(w),'grid_parameters':[a,b]}

def run():
    allresults={}
    for n,L,T in [(13,1837,F(3,5)),(14,2315,F(3,4))]:
        check_quantum_bound(n,T,L)
        base=classic(n,L)
        intervals,tries=make_intervals(n,T)
        verified={
            'n':n, 'L':L,'target':str(T),'intervals':len(intervals),
            'splits_evaluated':tries,'max_depth':max(d for *_,d in intervals),
            'smallest_interval_lower':str(min(v for _,_,v,_ in intervals)),
            **base,
            'certificate_intervals':[[str(l),str(r)] for l,r,_,_ in intervals]
        }
        allresults[str(n)]=verified
        print(f'PASS D_{n}: g_n(v)>{T} over [0,{n-1}/{n}] using {len(intervals)} rational intervals, max depth {verified["max_depth"]}; L={L}')
    target=Path(__file__).with_name('V15_RATIONAL_CERTIFICATES.json')
    target.write_text(json.dumps(allresults,ensure_ascii=False,indent=2)+'\n')
    print('WROTE',target)

if __name__=='__main__':run()
