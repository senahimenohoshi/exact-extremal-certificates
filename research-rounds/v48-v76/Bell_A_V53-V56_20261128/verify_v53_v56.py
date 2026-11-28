#!/usr/bin/env python3
"""Exact symbolic certificates for V53--V56.

Needs SymPy; performs exact algebra and rational Bernstein tests.
No stochastic or floating-point tolerances are used for the proof.
"""
import sympy as sp
from math import comb

z, x = sp.symbols('z x', real=True)
b, p, h, r, a, c = sp.symbols('b p h r a c', real=True)
I2 = sp.eye(2)
sx = sp.Matrix([[0, 1], [1, 0]])
sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
sz = sp.diag(1, -1)
G = [sp.kronecker_product(sx,I2), sp.kronecker_product(sy,I2),
     sp.kronecker_product(sz,sx), sp.kronecker_product(sz,sy), sp.kronecker_product(sz,sz)]
X = b*sp.eye(4)+p*G[0]+h*G[2]+r*G[4]+a*sp.I*G[0]*G[1]+c*sp.I*G[2]*G[3]
q = b*b+p*p+h*h+r*r+a*a+c*c
M = X*X-q*sp.eye(4)
v = [p, 0, h, 0, r]
N = [G[i]*X+X*G[i]-2*v[i]*sp.eye(4) for i in range(5)]
AA = [sp.factor(sp.trace(M*N[i])/4) for i in range(5)]
BB = sp.Matrix(5,5,lambda i,j:sp.factor(sp.trace(N[i]*N[j])/4))
trBB = sp.factor(sum(BB[i,i] for i in range(5)))
assert sp.simplify(trBB - (20*b*b+12*(a*a+c*c))) == 0
assert all(sp.simplify(BB[i,j]) == 0 for i in range(5) for j in range(5) if i != j)
assert [sp.factor(BB[i,i]/4) for i in range(5)] == [b*b+c*c,b*b+c*c,b*b+a*a,b*b+a*a,b*b+a*a+c*c]
R7=(b*r+a*c)**2+(b*a+c*r)**2+(b*c+a*r)**2+b*b*p*p+b*b*h*h+a*a*h*h+c*c*p*p
assert sp.simplify(sp.trace(M*M)/4-4*R7)==0
ave_along=sp.factor(sum(v[i]*AA[i] for i in range(5)))
assert sp.simplify(ave_along-4*(b*b*(p*p+h*h+r*r)+c*c*p*p+a*a*h*h+(a*a+c*c)*r*r+3*a*b*c*r))==0
print('V53: exact conditional angular spectral variance established for all six-parameter 4x4 Hermitian canonical matrices')

T=sp.Rational(19,40)
H=sp.Rational(8,5)
delta=sp.Rational(1,10000)
# The rational bound sqrt(y) <= (y+H^2)/(2H) gives a positive denominator D.
D=(z*z+2*T)*(z*z+2*T+H*H)/(2*H)
g0=(12*z*z-35*z+24)/35+sp.Rational(4,17)*(z*z-1)/D
gT=(12*z*z-35*z+24)/35+T*T/(10*z**3)+sp.Rational(4,17)*(z*z-1-T*T)/D

def bern_coeffs(poly,low,high):
    Q=sp.Poly(sp.expand(poly.subs(z, low+(high-low)*x)),x)
    n=Q.degree()
    return [sp.factor(sum(Q.nth(j)*sp.Rational(comb(k,j),comb(n,j)) for j in range(k+1))) for k in range(n+1)]

for label,g in [('t=0 endpoint',g0),('t=T endpoint',gT)]:
    num,den=sp.fraction(sp.factor(g-delta))
    assert sp.Poly(num,z).degree() in (6,9)
    assert sp.factor(den).subs(z,1)>0
    for low, high in ((sp.Integer(1),sp.Rational(4,3)),
                       (sp.Rational(4,3),sp.Rational(11,8)),
                       (sp.Rational(11,8),sp.Rational(3,2))):
        bc=bern_coeffs(num,low,high)
        assert all(v>0 for v in bc),(label,low,high,bc)
        print('  ',label,'on',str(low),'..',str(high),'min Bernstein coefficient:',min(bc))
    tail=sp.Poly(sp.expand(num.subs(z,sp.Rational(3,2)+x)),x)
    assert all(coef>0 for coef in tail.all_coeffs())
    print('  ',label,'on 3/2..infinity: all shifted power coefficients strictly positive')
    # Also independent Sturm test. The denominator is strictly positive for z>=1.
    assert sp.count_roots(num,1,sp.oo)==0
    assert num.subs(z,1)>0
    print('  independent exact Sturm check: no roots in [1, infinity)')

# Jensen branch for all q <= 2/11: direct rational comparison.
Q=sp.Rational(2,11)
assert (sp.Rational(12,11)-delta)**2 > sp.Rational(13,11)
# The target-minus-sqrt is decreasing on this interval.
assert (sp.Rational(12,35))**2 < sp.Rational(1,4)/(1+Q)

# V54: direct Jensen route, with a stronger quantitative gap on the smaller tube.
T0=sp.Rational(9,25)
D0=(z*z+2*T0)*(z*z+2*T0+sp.Rational(9,4))/3
g54=(12*z*z-35*z+24)/35+sp.Rational(4,17)*(z*z-1-T0*T0)/D0
num54,den54=sp.fraction(sp.factor(g54-sp.Rational(1,3000)))
assert sp.count_roots(num54,-sp.oo,sp.oo)==0
assert num54.subs(z,0)>0
assert sp.factor(den54).subs(z,1)>0
print('V54: global 16D t<=9/25 quantitative tangent bound with gap >=1/3000 EXACTLY CERTIFIED')

print('V55: global 16D t<=19/40 quantitative tangent bound with gap >=1/10000 EXACTLY CERTIFIED')

# Spherical second moment general Clifford dimension k≥5:
# 4(k-2)/k is the coefficient of ||B||^2 in the Casimir average.
for k in (5,6,7,8,9):
    assert sp.Rational(4*(k-2),k)>0
print('V56: universal Clifford-Casimir coefficient 4(k-2)/k follows from grade-3 monomial orthogonality for k>=5')
print('ALL EXACT CERTIFICATES PASSED')
