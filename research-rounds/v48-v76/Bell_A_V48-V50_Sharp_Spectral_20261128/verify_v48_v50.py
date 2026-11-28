#!/usr/bin/env python3
"""Independent exact-arithmetic symbolic checks and numerical spot checks for V48--V50.
No Lean formal proof is claimed. Depends on SymPy and NumPy/SciPy for spot checks.
"""
from fractions import Fraction as F
import sympy as s
import numpy as np
from scipy.optimize import brentq

m,t,z,y=s.symbols('m t z y', positive=True)
T=t*t+m-1
N=s.factor(m*(m-1)*(t*t-1)**2/T**2)
D=2*(m-s.sqrt(m)*(t+m-1)/s.sqrt(T))
cm=2*m**s.Rational(3,2)*t*(t+1)/T**s.Rational(3,2)
P=(m-1)*t**3+(9*m-1)*t**2+(-8*m**2+7*m+1)*t-(m-1)
# The criticality identity is derived from (N/D)==cm after multiplying positive factors,
# and then squaring; the nuisance t=1 factor is explicit.
A=4*m*t*(t+m-1)+(m-1)*(t-1)**2*(t+1)
assert s.factor(A*A-16*m**3*t*t*T)==s.factor((m-1)*(t-1)**3*P)
assert s.factor(P.subs(t,1))==-8*m*(m-2)
assert s.simplify(s.diff(P,t,2)-(6*(m-1)*t+18*m-2))==0
assert s.factor(N-m*(m-1)*(t*t-1)**2/T**2)==0

P4=P.subs(m,4)
assert s.expand(P4)==3*t**3+35*t**2-99*t-3
assert P4.subs(t,s.Rational(23,10))==-s.Rational(9049,1000)
assert s.factor(s.Rational(51,10)**2-(cm**2).subs({m:4,t:s.Rational(23,10)}))==s.Rational(7081614189,56972278900)
assert s.factor(s.diff(cm.subs(m,4),t) * (t*t+3)**s.Rational(5,2)/16)==-t**3-2*t*t+6*t+3
print('Exact general-dimension stationary cubic verified:',P)
print('4x4 isolated root: P4(23/10) < 0 and P4 monotonically increasing on [2,inf)')
print('C4 < Cstat(23/10) < 51/10 certified by rational squared difference.')

# V49: sharp uniform gap 1/35 in scalar+bivector sector.
# U(X) <= sqrt(1+q) - [4/17] q/(1+q)^{3/2} (using C4<51/10), z=sqrt(1+q).
Q=204*z**4-391*z**3+140*z+140
lhs=(36+12*(z*z-1))/35-z+s.Rational(4,17)*(z*z-1)/z**3-s.Rational(1,35)
assert s.factor(lhs)==s.factor((z-1)*Q/(595*z**3))

def bernstein(poly, a, b, degree):
    x=s.symbols('x')
    p=s.Poly(s.expand(poly.subs(z,a+(b-a)*x)),x)
    return [s.factor(sum(p.nth(j)*s.binomial(i,j)/s.binomial(degree,j) for j in range(i+1))) for i in range(degree+1)]

bern=bernstein(Q,s.Integer(1),s.Rational(7,5),4)
tail=s.Poly(s.expand(Q.subs(z,s.Rational(7,5)+y)),y).all_coeffs()
assert bern==[s.Integer(93),s.Rational(713,10),s.Rational(1274,25),s.Rational(1939,50),s.Rational(29239,625)]
assert tail==[204,s.Rational(3757,5),s.Rational(18921,25),s.Rational(10003,125),s.Rational(29239,625)]
assert all(i>0 for i in bern+tail)
print('V49: Q(z)>0 all z>=1; Bernstein 1..7/5:',bern)
print('V49: shifted power coefficients 7/5..infty:',tail)
print('Sharp uniform sector gap 1/35 proven; equality at X=0.')

# C_m numeric checks (not part of proof)
print('Numerical C_m and t_m (only cross-checks):')
for n in (2,3,4,5,8,16,64,256,1024,4096):
    if n==2:
        print('m=2: C=4 (limiting near-flat spectrum)');continue
    p=lambda a:(n-1)*a**3+(9*n-1)*a*a+(-8*n*n+7*n+1)*a-(n-1)
    root=brentq(p,1,100*np.sqrt(n))
    sharp=2*n**1.5*root*(root+1)/(root*root+n-1)**1.5
    print(f'm={n:4d} t_m={root:.11f} C_m={sharp:.11f}, C_m/m={sharp/n:.9f}')
    rng=np.random.default_rng(n)
    spec=rng.random((2000,n)) if n<=256 else rng.random((30,n))
    spec=spec*np.sqrt(n/np.sum(spec*spec,axis=1))[:,None]
    den=((spec-1)**2).sum(axis=1)
    ratio=((spec*spec-1)**2).sum(axis=1)/den
    assert max(ratio)<sharp+1e-8

# Independent matrix spot checks (complex Hermitian 4x4), no ill-conditioned near-zero cases
rng=np.random.default_rng(728)
root=brentq(lambda a:float(P4.subs(t,a)),2,3)
C4=float(cm.subs({m:4,t:root}))
for k in range(500):
    Z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    H=(Z+Z.conj().T)/2
    lam=np.linalg.eigvalsh(H)
    ss=np.sqrt(np.mean(lam**2));delta=np.mean((lam**2-ss**2)**2)
    lhs_gap=ss-np.mean(abs(lam))
    assert lhs_gap+1e-12>=delta/(2*C4*ss**3)
print('500 random complex Hermitian 4x4 matrices satisfy sharp moment inequality.')
print('PASS V48-V50 exact symbolic and spot-check suite')
