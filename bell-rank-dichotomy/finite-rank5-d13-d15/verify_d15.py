#!/usr/bin/env python3
"""V15 D15 full rank-five Bell obstruction, pure rational arithmetic.

Run: python3 verify_d15.py
Certificate searches only for a rational finite partition and then checks
strict inequalities on every leaf; no floating point or numerical optimizer.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import importlib.util

n=15
mu=F(2,n)
M=n*(n-1)//2
GOAL=F(919,1000)
SCALE=10**9

# Exact directed square roots, with integer check after rounding.
def sqrt_up(x):
    x=F(x)
    assert x>=0
    q=isqrt(x.numerator*SCALE*SCALE//x.denominator)
    if q*q*x.denominator < x.numerator*SCALE*SCALE: q+=1
    y=F(q,SCALE)
    assert y*y>=x
    return y

def sqrt_down(x):
    x=F(x)
    assert x>=0
    q=isqrt(x.numerator*SCALE*SCALE//x.denominator)
    y=F(q,SCALE)
    assert y*y<=x
    return y

sqrt_mu_up=sqrt_up(mu)

def j_lower(v_left,v_right):
    # Tangent/Jensen remainder J(v): numerator monotone;
    # denominator bound evaluated at interval right endpoint.
    B_up=mu+F(n-4,n-2)*sqrt_up(F(n-1,n)*v_right)
    return F(n-2)*v_left/(sqrt_mu_up*(sqrt_up(B_up)+sqrt_mu_up)**2)

def rectangle_deficit_lower(vl,vr,zl,zr):
    """An exact lower bound for the two-parameter deficit.

    z = tr(S^2), S = sum_i p_i u_i u_i^T.
    Valid for 0<=v<=1/50, 1/5<=z<=1.
    """
    assert F(0)<=vl<=vr<=F(1,50)
    assert F(1,5)<=zl<=zr<=1
    J=j_lower(vl,vr)
    A_up=mu+sqrt_up(F(2*(n-2),n)*vr)
    sqrtA_up=sqrt_up(A_up)
    T_lo=(zl-F(1,n)-vr)/2
    assert T_lo>0
    # First angular lower bound from a_ij <= A(v).
    X0=T_lo/(A_up*sqrtA_up)
    # Second angular lower bound by weighted Jensen and spectral control.
    lambda_up=F(1,5)+sqrt_up(F(4,5)*(zr-F(1,5)))
    p2_up=F(1,n)+vr
    assert F(2)*p2_up < F(1,5) <= lambda_up
    C_up=lambda_up*p2_up-p2_up*p2_up
    assert C_up>0
    # T^(5/2)/C^(3/2), evaluated with downward sqrt(T), upward sqrt(C).
    X1=T_lo*T_lo*sqrt_down(T_lo)/(C_up*sqrt_up(C_up))
    X=max(X0,X1)
    # Positive fourth-order angular remainder and Cauchy/ Jensen:
    # sum t^4/a^(7/2) >= (sum t^2/a^(3/2))^2 / sum sqrt(a)
    # and sum sqrt(a) <= M sqrt(mu).
    return J+X+F(5,4)*X*X/(M*sqrt_mu_up)

def search_partition(vl,vr,zl,zr,limit=35):
    todo=[(vl,vr,zl,zr,0)]
    leaves=[]
    tests=0
    while todo:
        a,b,c,d,k=todo.pop();tests+=1
        val=rectangle_deficit_lower(a,b,c,d)
        if val>GOAL:
            leaves.append((a,b,c,d,k,val))
            continue
        assert k<limit, (a,b,c,d)
        # Deterministic recursive bisection; endpoints are exact Fractions.
        if (b-a)/F(1,50) > (d-c)/F(3,200):
            m=(a+b)/2
            todo.extend([(a,m,c,d,k+1),(m,b,c,d,k+1)])
        else:
            m=(c+d)/2
            todo.extend([(a,b,c,m,k+1),(a,b,m,d,k+1)])
    # Because the full binary recursion bisects each rejected rectangle,
    # its accepted leaves cover exactly the input rectangle.
    assert sum((b-a)*(d-c) for a,b,c,d,_,_ in leaves)==(vr-vl)*(zr-zl)
    return leaves,tests

def classical_exact():
    src=Path(__file__).with_name('verify_dn_dependency.py')
    spec=importlib.util.spec_from_file_location('verify_dn_dep',src)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    w=mod.WITNESSES[n]
    assert sorted(map(abs,w))==list(range(n))
    assert mod.bell_score(w)==2870
    a,b=mod.RATIONAL[n]
    U,N,D=mod.cert_bound(n,a,b)
    assert U==2870
    return {'witness':list(w),'grid':[a,b],'N':N,'grid_defect':D}

def main():
    # High-variance tail: J(v) strictly increases in v since
    # v/(sqrt(mu+c sqrt(v))+sqrt(mu))^2=(sqrt(mu+c sqrt(v))-sqrt(mu))^2/c^2.
    # Thus J(v)>=J(1/50)>GOAL for v>=1/50.
    assert j_lower(F(1,50),F(1,50))>GOAL
    low,test_low=search_partition(F(0),F(1,50),F(1,5),F(43,200))
    high,test_high=search_partition(F(0),F(1,50),F(43,200),F(1))
    allleaves=low+high
    assert len(allleaves)==1707, len(allleaves)
    assert test_low+test_high==3412, (test_low,test_high)
    assert max(e[4] for e in allleaves)<=18
    assert all(e[5]>GOAL for e in allleaves)
    classical=classical_exact()
    # Q_3 <= (14 sqrt(30) - 919/1000)^2 /2 < 2870.
    diff=F(14*14*30-2*2870)+GOAL*GOAL
    assert diff>0 and diff*diff < 4*GOAL*GOAL*14*14*30
    out={
        'theorem':'Q_15(Schmidt number <= 3) <= 0.5*(14*sqrt(30)-919/1000)^2 < 2870',
        'T':str(GOAL),'high_variance_cutoff':'1/50',
        'rectangles':len(allleaves),'node_tests':test_low+test_high,
        'max_depth':max(e[4] for e in allleaves),
        'minimal_certified_rectangle_bound':str(min(e[-1] for e in allleaves)),
        'classical':classical,
        'accepted_rectangles':[[str(a),str(b),str(c),str(d)] for a,b,c,d,_,_ in allleaves]
    }
    outpath=Path(__file__).with_name('V15_D15_RECTANGLE_CERTIFICATE.json')
    outpath.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print('PASS D15: high-variance tail + 1707 exact rational rectangles')
    print('PASS 3412 deterministic interval tests; all positive lower deficits')
    print('PASS Q_15(SN<=3) <= 0.5*(14 sqrt(30)-919/1000)^2 < 2870 = L_15')
    print('WROTE:',outpath)

if __name__=='__main__':main()
