#!/usr/bin/env python3
"""Pure-rational certificate for new type-A and normalized type-B Schmidt<=3 tails.
Rational computations certify every integer n>=345 (A) and >=166 (B).
Analytic inputs: V17 radial finite-atom energy-distance bound and V3 3-sphere rank-based
constructive 1-bit lower bounds.  The mathematical inputs are separately proved in PROOF.md.
"""
from fractions import Fraction as F

# 1607521/1136689 < sqrt(2): exact Pell gap.
SQRT2_LO=F(1607521,1136689)
assert SQRT2_LO**2 < 2
assert SQRT2_LO>F(7,5)

E=F(48,35)
D_A=F(16,27)  # N=n atomic empirical projection discrepancy
D_B=F(4,27)   # N=2n antipodal atomic empirical projection discrepancy

# Express G_A(n)=(one-bit classical constructive lower)-(rank5 upper), divided by n.
# G_A(n)/n = a*n**2 + b*n + c - d/n**2.
# Every occurrence of sqrt(2) in this function has *positive* coefficient for n>=3.
def a_gap_over_n(n, rt=SQRT2_LO):
    n=F(n)
    return (rt/6-F(288,1225))*n**2 +(1-rt)*n/2 +rt/3-F(1,2)+F(64,315)-F(32,729)/n**2

def a_gap_prime(n,rt=SQRT2_LO):
    n=F(n)
    return 2*(rt/6-F(288,1225))*n+(1-rt)/2+F(64,729)/n**3

def a_gap_second(n,rt=SQRT2_LO):
    n=F(n)
    return 2*(rt/6-F(288,1225))-F(192,729)/n**4

# B lower = (2sqrt(2)/3)n(n-1)(n-2)+3n^2-2n.
# B upper = n[1+(48n/35 -1 -4/(27n))/sqrt(2)]^2.
# Coefficient of sqrt(2) in expanded B gap is positive for n>=3.
def b_coeffs(rt=SQRT2_LO):
    return (
       2*rt/3-F(1152,1225),
       F(153,35)-F(118,35)*rt,
       F(-2077,630)+7*rt/3,
       F(4,27)*(rt-1),
    )

def b_gap(n,rt=SQRT2_LO):
    n=F(n)
    a3,a2,a1,a0=b_coeffs(rt)
    return a3*n**3+a2*n**2+a1*n+a0-F(8,729)/n

def b_gap_prime(n,rt=SQRT2_LO):
    n=F(n);a3,a2,a1,_=b_coeffs(rt)
    return 3*a3*n**2+2*a2*n+a1+F(8,729)/n**2

def b_gap_second(n,rt=SQRT2_LO):
    n=F(n);a3,a2,_,_=b_coeffs(rt)
    return 6*a3*n+2*a2-F(16,729)/n**3

def b_gap_third(n,rt=SQRT2_LO):
    n=F(n);a3,_,_,_=b_coeffs(rt)
    return 6*a3+F(48,729)/n**4

def audit():
    # Algebraic rational lower bound. Note sqrt(2) coefficients are nonnegative.
    for n in [166,345,1000]:
        assert F(n-1)*(n-2)/6 >=0 # sqrt2 coefficient in A gap/n
        assert F(2,3)*n**3-F(118,35)*n*n+F(7,3)*n+F(4,27)>0 # B gap
    assert a_gap_over_n(344)<0  # only marks threshold of THIS sufficient comparison
    assert a_gap_over_n(345)>0
    assert a_gap_prime(345)>0
    assert a_gap_second(345)>0
    # a_gap'''(x)>0 for all x>0; so second, first, function increase for x>=345.
    assert b_gap(165)<0
    assert b_gap(166)>0
    assert b_gap_prime(166)>0
    assert b_gap_second(166)>0
    assert b_gap_third(166)>0
    # b_gap''''(x) = -192/(729*x**5)<0, but b_gap'''(x)>=6*a3>0
    assert b_coeffs()[0]>0
    # finite extra checks with high precision inputs not needed mathematically
    print('PASS: sqrt(2) Pell lower bound, exact coefficients and positivity derivatives.')
    print('TYPE A: for every integer n>=345, L_1bit(A_{n-1})>V_5(A_{n-1})>=Q(SN<=3).')
    print('TYPE B: for every integer n>=166, L_1bit(B_n unit roots)>V_5(B_n)>=Q(SN<=3).')
    print('Guaranteed G_A(345)/345 >',float(a_gap_over_n(345)))
    print('Guaranteed G_B(166) >',float(b_gap(166)))

if __name__=='__main__': audit()
