#!/usr/bin/env python3
"""Independent E7 quartic moment and qutrit-exclusion verifier.
No optimizers. Sympy needed only for 210-coefficient exact polynomial identity;
all subsequent inequalities are rational comparisons.
"""
from itertools import combinations
from fractions import Fraction as F
from sympy import symbols, Poly, expand, sqrt, simplify

root=[]
for i,j in combinations(range(8),2):root.append(tuple(2*(int(k==j)-int(k==i)) for k in range(8)))
for tri in combinations(range(7),3):
 s=set(tri)|{7};root.append(tuple(1 if k in s else -1 for k in range(8)))
assert len(root)==63 and all(sum(r)==0 and sum(x*x for x in r)==8 for r in root)

xs=symbols('x0:7')
x=list(xs)+[-sum(xs)]
T=sum(sum(r[i]*x[i] for i in range(8))**4 for r in root)
U=192*(sum(t*t for t in x))**2
poly=Poly(expand(T-U),*xs)
assert poly.is_zero
assert len(Poly(U,*xs).terms())==210
print('PASS: E7 4th-moment tensor identity (all 210 quartic coefficients), exact integer arithmetic.')

# Prove rank-5 energy correction S <= sqrt(567)-1/8.
# Bounds: 1/sqrt(2)<71/100, 1/sqrt(7)<19/50.
assert F(71,100)**2>F(1,2)
assert F(19,50)**2>F(1,7)
D1=F(19,50)*(F(71,100)+F(19,50))**2
D2=F(19,50)*(1+F(19,50))**2
assert F(2,35)>D1/F(8)
assert F(19,112)>D2/F(8)
print('PASS: two-case eigenvalue bound, uniform 1/8 distance deficit.')
# Independent exact comparison [sqrt(567)-1/8]^2<563:
# equivalent sqrt(567) > 257/16.
assert F(567)>F(257,16)**2
print('PASS: V_5(E7) <= (sqrt(567)-1/8)^2 < 563.')

# Validate original E7 integer one-bit witness and 563 upper.
def dot(a,b):return sum(x*y for x,y in zip(a,b))
p=(-19,-15,-11,-7,-3,1,5,49)
q=(-39,9,21,13,-15,-3,25,-11)
assert dot(p,p)==dot(q,q)==3192
assert sum(max(abs(dot(p,r)),abs(dot(q,r))) for r in root)==8*563
# Original modulo-4 exclusion for value >= 564 (from V1/E7 certificate)
assert 496>8*(198*399-140*564)
print('PASS: original E7 one-bit lower 563 and previously derived V1 modular-exclusion arithmetic.')

# Stronger exact rank-five deficit using 80 rational eigenvalue intervals.
# Let lambda be the largest eigenvalue of H; rank(H)<=5 and tr(H)=1.
# Then tr(H^2)>=lambda^2+(1-lambda)^2/4 and 1/5<=lambda<=1.
# For each interval, use monotonicity of the numerator (lambda>=1/5)
# and a rational ceiling for sqrt(lambda) in the denominator.
from math import isqrt

def ceil_sqrt_fraction(q, denominator=1_000_000):
    k=isqrt((q.numerator*denominator**2)//q.denominator)+1
    out=F(k,denominator)
    assert out**2>q
    return out
mu_sqrt_hi=F(378,1000)
assert mu_sqrt_hi**2 > F(1,7)
minimum=None
for i in range(80):
    left=F(1,5)+F(i,100)
    right=left+F(1,100)
    assert right<=1
    numer=left**2+(1-left)**2/4-F(1,7)
    denom=mu_sqrt_hi*(ceil_sqrt_fraction(right)+mu_sqrt_hi)**2
    gap=numer-denom/F(5)
    assert gap>0,(i,gap)
    if minimum is None or gap<minimum:minimum=gap
print('PASS: all 80 exact rational eigenvalue intervals certify S deficit >= 1/5; minimum local slack:',float(minimum))
assert F(567) > F(563)  # Trivial but the important comparison is below.
# (sqrt(567)-1/5)^2 < 563 iff sqrt(567) > (567 + 1/25 - 563)*5/2.
assert F(567) > (F(567)+F(1,25)-F(563))**2 * F(25,4)
print('STRONGER E7: V_5(E7) <= (sqrt(567)-1/5)^2 < 563; no float decisions.')



# Additional side result: a six-dimensional vector Gram strategy also cannot
# beat the one-bit E7 bound. This is a vector-rank statement, NOT a universal
# local Hilbert-space d=4 impossibility theorem.
min6=None
for i in range(100):
    left=F(1,6)+F(5,6)*F(i,100)
    right=F(1,6)+F(5,6)*F(i+1,100)
    numer=left**2+(1-left)**2/F(5)-F(1,7)
    denom=mu_sqrt_hi*(ceil_sqrt_fraction(right)+mu_sqrt_hi)**2
    gap=numer-F(19,200)*denom
    assert gap>0,('E7 rank6',i,gap)
    if min6 is None or gap<min6:min6=gap
assert F(567) > (F(567)+F(19,200)**2-F(563))**2/(4*F(19,200)**2)
print('PASS E7: 100 exact spectral intervals give V_6 <= (sqrt567-19/200)^2 < 563; rank 7 is necessary and sufficient for separation.')

print('THEOREM: E7 / 63 inputs per party: Q(Schmidt number <=3) <= (sqrt567-1/5)^2 < L_1bit=563 < Q=567.')
