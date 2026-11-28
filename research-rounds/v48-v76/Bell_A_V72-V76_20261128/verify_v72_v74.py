#!/usr/bin/env python3
"""Independent finite/exact checks for V72--V74. SymPy and mpmath for non-algebraic validation."""
from fractions import Fraction as Q
import math

# V72: algebraic coefficient and finite N=6 in R4.
def coeff(d,N):
    # E <= a + b sqrt(2) with a,b rational.
    a=Q(1,N)
    b=(1-Q(1,8*d)-Q(15,128*d*(d+2)))-Q(107,128*N)
    return a,b

a,b=coeff(4,6)
assert a==Q(1,6) and b==Q(2533,3072)
# exact comparison: sqrt 2 < (4/3-a)/b, since rhs squared >2
rhs=(Q(4,3)-a)/b
assert rhs>0 and rhs*rhs>2
print('V72: weighted-support R3 to R4 requires >=7 settings, verified',a,b,rhs)

# V73: strict concavity of f(x) with f''(x)<=-5sqrt(2)/64; numerical thresholds used only as illustrations.
import mpmath as mp
mp.mp.dps=75
f=lambda x: mp.sqrt(1+mp.sqrt(1-x))
for d,N,target in [(5,12,64/(15*mp.pi)),(6,19,mp.mpf(48)/35)]:
    x=mp.mpf(N-d)/(d*(N-1))
    j=1/mp.mpf(N)+(1-1/mp.mpf(N))*f(x)
    rate=mp.mpf(N-1)/N *5*mp.sqrt(2)/128
    vcrit=(j-target)/rate
    assert vcrit>0
    print('V73: d,N',d,N,'Welch Jensen gap',mp.nstr(j-target,23),'necessary Var <',mp.nstr(vcrit,23))

# ETF obstructions, exact parity from minimal polynomials (in particular theta^2 not square integer)
from math import isqrt
for N,d in [(12,5),(19,6)]:
    # theta^2=(N-2d)^2*(N-1)/(d*(N-d))
    theta2=Q((N-2*d)**2*(N-1),d*(N-d))
    num,den=theta2.numerator,theta2.denominator
    assert not (isqrt(num)**2==num and isqrt(den)**2==den)
    assert N>=2*d
    print('V73: real ETF ruled out by Seidel parity; N,d',N,d,'theta^2',theta2)

# V74: asymptotic weighted MUB threshold exact algebra.
import sympy as s
z=s.sqrt(2); A=s.Rational(7,8)*z-1;Qm=5*z/64; h=z/8
b0=s.simplify(2*A-Qm)
T=s.simplify(A/(Qm+1/(1/h-2/b0)))
alpha=s.simplify(1+T)
assert s.simplify(T-(s.Rational(1241368,334273)-s.Rational(868512,334273)*z))==0
assert 0.03<float(T)<0.05
print('V74: weighted MUB threshold alpha =',alpha,'~',s.N(alpha,25))
# The gain over the equal-weight V69 constant is checked numerically, not an exact symbolic theorem about V69.
assert float(alpha)<1.042241099822979

# Finite d expectation check for d=256 and three mutually unbiased bundles, each randomly Haar-rotated.
def e(n):
    n=mp.mpf(n)
    return 2**(n-1)*mp.gamma(n/2)**2/(mp.sqrt(mp.pi)*mp.gamma(n-mp.mpf('0.5')))
for d in (64,256,1024):
    g=d//2+1; m=math.ceil(1.05*d)
    blocks=[g,g,m-2*g]
    assert blocks[-1]>0
    fd=mp.sqrt(1+mp.sqrt(1-mp.mpf(1)/d))
    Bd=(1+(d-1)*mp.sqrt(2))/d
    ed=e(d); eprev=e(d-1)
    losses=[ed-(fd+(Bd-fd)/block) for block in blocks]
    assert min(losses)>0
    weights=[(1/x)/sum(1/y for y in losses) for x in losses]
    energy=ed-sum(w*w*x for w,x in zip(weights,losses))
    print('V74: d,m,blocks =',d,m,blocks,'expected gap =',mp.nstr(energy-eprev,15),'third weight',mp.nstr(weights[-1],9))
    assert energy>eprev
print('ALL V72-V74 CHECKS PASSED')
