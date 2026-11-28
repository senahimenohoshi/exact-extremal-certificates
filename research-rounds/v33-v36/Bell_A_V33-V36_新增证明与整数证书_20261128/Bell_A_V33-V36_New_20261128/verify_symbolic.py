#!/usr/bin/env python3
"""Exact symbolic unit tests for V34/V35; not a complete Lean proof."""
import sympy as s
I=s.I
X=s.Matrix([[0,1],[1,0]]);Y=s.Matrix([[0,-I],[I,0]]);Z=s.diag(1,-1);E=s.eye(2)
Gamma=[s.kronecker_product(X,E),s.kronecker_product(Y,E),
       s.kronecker_product(Z,X),s.kronecker_product(Z,Y),s.kronecker_product(Z,Z)]
for j in range(5):
 for k in range(5):
  assert Gamma[j]*Gamma[k]+Gamma[k]*Gamma[j] == (2*s.eye(4) if j==k else s.zeros(4))
r=s.symbols('r',positive=True,real=True)
endpoint=s.simplify(s.integrate(s.Rational(3,2)*r**2*(s.sqrt(2+2*r)+s.sqrt(2-2*r)), (r,0,1)))
assert endpoint==s.Rational(44,35)
t=s.symbols('t',real=True)
S4=s.simplify(s.integrate(s.Rational(3,4)*(1-t**2)*s.sqrt(2-2*t),(t,-1,1)))
assert S4==s.Rational(48,35)
a=s.Rational(3,5);b=s.Rational(4,5);Q=I*Gamma[0]*Gamma[1];B=a*Gamma[0]+b*Q
assert B*B==s.eye(4) and s.trace(B)==0 and B.H==B
rho=sum((s.trace(G*B)/4)**2 for G in Gamma)
assert rho==a*a
print('Clifford 5 exact anticommutators PASS')
print('canonical involution trace/flatness/projection PASS')
print('exact S4 potential',S4, 'pure bivector cross potential',endpoint)
print('V35 angular Fourier argument is written out in V35_CLIFFORD_POTENTIAL.md')
print('symbolic unit tests PASS')
