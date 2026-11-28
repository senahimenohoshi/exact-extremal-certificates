#!/usr/bin/env python3
"""Exact 4x4 Clifford reduction plus 1D integral crosscheck for V52."""
import sympy as s
import numpy as np
from scipy.integrate import quad
z=s.symbols('z', real=True)
b,p,h,r,a,c=s.symbols('b p h r a c',real=True)
i=s.I
sx=s.Matrix([[0,1],[1,0]]);sy=s.Matrix([[0,-i],[i,0]]);sz=s.diag(1,-1); i2=s.eye(2)
G=[s.kronecker_product(sx,i2),s.kronecker_product(sy,i2),s.kronecker_product(sz,sx),s.kronecker_product(sz,sy),s.kronecker_product(sz,sz)]
assert G[0]*G[1]*G[2]*G[3]*G[4]==-s.eye(4)
X=b*s.eye(4)+p*G[0]+h*G[2]+r*G[4]+a*i*G[0]*G[1]+c*i*G[2]*G[3]
q=b*b+p*p+h*h+r*r+a*a+c*c
var=s.factor(s.trace((X*X-q*s.eye(4))**2)/4)
squares=4*((b*r+a*c)**2+(b*a+c*r)**2+(b*c+a*r)**2+(b*p)**2+(b*h)**2+(a*h)**2+(c*p)**2)
assert s.expand(var-squares)==0
S=s.expand(squares+4*b*b+s.Rational(12,5)*(a*a+c*c))
print('Exact 7-square identity proved by symbolic 4x4 Clifford multiplication.')
print('S(X)=',s.factor(S))

A,B=s.symbols('A B',positive=True)
def closed(A,B):
    u=A+B; l=A-B
    return ((B*B-A*A)*(u**1.5-l**1.5)/2+3*A*(u**2.5-l**2.5)/5-3*(u**3.5-l**3.5)/14)/B**3
rng=np.random.default_rng(289)
for _ in range(100):
    v=rng.random()*2.5
    qq=v*v+rng.random()*2
    aa=1+qq;bb=2*v
    numeric=quad(lambda zz: .75*(1-zz*zz)*np.sqrt(aa-bb*zz),-1,1,epsabs=1e-12)[0]
    formula=closed(aa,bb) if bb>1e-3 else numeric
    assert abs(numeric-formula)<1e-7,(v,qq,numeric,formula)
print('Closed 1D Clifford angular-integral formula checked on 100 independent cases.')
print('PASS V52 exact identities and external quadrature spot-check')
