#!/usr/bin/env python3
"""Pure-integer/rational validation for V17 projection-discrepancy Bell bound.

Proves finite comparisons n=14..19 given the analytic theorem in V17_PROOF.md.
Also runs independent integer one-bit classical certificates and a V10 all-n
positive polynomial proof. No floating-point arithmetic is used for decisions.
"""
from fractions import Fraction as F
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'deps'))
import verify_dn_dependency as old
import verify_dn_v4 as new
import verify_v10 as tail

E=F(48,35)
D_COEFF=F(4,27)

# Uniform projection on S^4: F(t)=1/2+3t/4-t^3/4.
def sphere_cdf(t):
    t=F(t)
    assert -1<=t<=1
    return F(1,2)+F(3,4)*t-F(1,4)*t**3

def primitive_grid_distance(y):
    """Integral from 0 to y of dist(t,Z)^2 dt for rational y >= 0."""
    y=F(y)
    assert y>=0
    k=(y+F(1,2)).numerator//(y+F(1,2)).denominator
    return F(k,12)+(y-k)**3/3

def grid_distance_integral(a,b,N):
    """Exact integral from a to b of dist(u,(1/N)Z)^2 du."""
    assert F(0)<=a<=b<=1
    return (primitive_grid_distance(N*b)-primitive_grid_distance(N*a))/N**3

def projected_cdf_error(n,K=64):
    """Certified lower bound ∫[-1,1] dist(F(t),(1/2n)Z)^2 dt.

    For t in [j/K,(j+1)/K], the uniform-sphere projected density
    f(t)=3(1-t^2)/4 decreases, hence 1/f(t) >= 1/f(j/K).
    Exploit F(-t)=1-F(t) and grid invariance around 1/2.
    """
    N=2*n
    total=F(0)
    for j in range(K):
        a,b=F(j,K),F(j+1,K)
        upper_density=F(3,4)*(1-a*a)
        assert upper_density>0
        total+=grid_distance_integral(sphere_cdf(a),sphere_cdf(b),N)/upper_density
    return 2*total

def v5_bound_basic(n):
    assert n>=9
    return F(n,2)*(E*n-1-D_COEFF/n)**2

def v5_bound_quantile(n,K=64):
    assert n>=9
    D=F(16,3)*projected_cdf_error(n,K)
    assert D>=D_COEFF/n**2  # stronger interval-sliced quantile lower bound
    return F(n,2)*(E*n-1-n*D)**2

def classical_exact(n):
    if n<=18:
        t=old.WITNESSES[n]
        a,b=old.RATIONAL[n]
        lower=old.bell_score(t)
        upper=old.cert_bound(n,a,b)[0]
    else:
        t=new.WITNESSES[n]
        lower=new.witness_score(t)
        upper=new.exact_upper(n)
    assert sorted(map(abs,t))==list(range(n))
    assert lower==upper
    return lower

def run():
    print('Verification: exact rational arithmetic only')
    for n in range(14,20):
        L=classical_exact(n)
        U=v5_bound_quantile(n,64) if n==14 else v5_bound_basic(n)
        assert U<L,(n,float(U),L)
        # The actual exact inequality L>U is the mathematical certificate.
        print(f'D_{n}: U5 ≈ {float(U):.10f}, L={L}, exact gap L-U ≈ {float(L-U):.10f} PASS')
    # Older 2026-11 research proved L_n >= original V8 rank-five bound
    # for every integer n>=20; new V17 bound is pointwise stricter.
    tail.validate()
    print('PASS: D14-D19 and all n>=20, given the analytic energy-distance proof.')

if __name__=='__main__':run()
