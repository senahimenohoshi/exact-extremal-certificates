#!/usr/bin/env python3
"""V30 exact constants / rational phase-transition and V31 norm identity tests.
The *variational inequality* in V30 uses the published 1994 Buja--Logan--Reeds--Shepp theorem;
this script checks all our algebra, plus independent random-matrix specializations.
"""
from fractions import Fraction as F
from math import gamma, sqrt, pi
import random

def k_constant(k):
 if k==1:return 2/sqrt(3)
 if k==2:return pi/sqrt(6)
 return 2**(k-1)*gamma(k/2)**2/(sqrt(pi)*gamma(k-.5))
# 1D finite exact optimum
for n in (2,3,4,5,7,10,30):
 x=list(range(n))
 s=sum(abs(x[i]+x[j])+abs(x[i]-x[j]) for i in range(n) for j in range(i+1,n))
 assert s==2*sum(i*i for i in range(n))
 H=sum(v*v for v in x)
 Q=F(s*s,2*H)
 assert Q==F(n*(n-1)*(2*n-1),3)
print('PASS exact rank-one finite-n formula all tested n, Q_n1 = n(n-1)(2n-1)/3')

# Strict phase separation with deliberately coarse pi & sqrt2 rational estimates.
# pi < 22/7, sqrt2 < 1414213562374 / 10^12; sqrt2 > 1414213562373 / 10^12.
rootlo=F(1414213562373,10**12);roothi=F(1414213562374,10**12)
assert rootlo**2<2<roothi**2
c5=F(1152,1225)
c6_lower=F(2**23,945**2)/F(22,7)**2
assert c5<F(2,3)*rootlo and c6_lower>F(2,3)*roothi
print('PASS rigorous rational gap: c5 < 2sqrt2/3 < c6, using pi < 22/7')
for k in range(1,11):
 print(f'  rank {k}: M_k={k_constant(k):.12f}, c_k={k_constant(k)**2/2:.12f}')

try:
 import numpy as np
except ImportError:
 print('numpy absent: skipped auxiliary random-matrix test; mathematical proofs not affected')
else:
 rg=np.random.default_rng(82371)
 for dim in (2,4):
  n=6
  lv=rg.uniform(.2,1.0,size=dim);lv/=np.linalg.norm(lv); D=np.diag(lv)
  X=rg.normal(size=(n,dim,dim))+1j*rg.normal(size=(n,dim,dim))
  H=(X+X.conj().transpose(0,2,1))/2
  def norm1(a):return np.abs(np.linalg.eigvalsh(a)).sum()
  def kernel(x,y):return (norm1(x+y)+norm1(x-y))/2
  J=sum(np.trace(np.linalg.solve(D,H[i])@np.linalg.solve(D,H[i])).real for i in range(n))
  # tr(D^-1 H D^-1 H) = sum_j,k |H_jk|² / (lambda_j lambda_k)
  J2=sum(np.sum(np.abs(H[i])**2/(lv[:,None]*lv[None,:])) for i in range(n))
  assert abs(J-J2)<1e-9
  S=sum(2*kernel(H[i],H[j]) for i in range(n) for j in range(i+1,n))
  Q=S*S/(2*J)
  Y=H*np.sqrt(n/J)
  E=sum(kernel(Y[i],Y[j]) for i in range(n) for j in range(n))/n**2
  radial=sum(norm1(Y[i]) for i in range(n))/n
  Q_emp=n**3/2*(E-radial/n)**2
  assert abs(Q-Q_emp)<1e-8
  print(f'PASS d={dim} arbitrary Schmidt D weighted matrix energy identity, Q={Q:.10f}')
 # 4x4 Clifford fifth-generator specialization: all five pair trace norms exactly 4*Euclidean.
 sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1.,-1.]).astype(complex)
 eye=np.eye(2)
 gam=np.array([np.kron(sx,eye),np.kron(sy,eye),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)])
 assert all(np.max(np.abs(gam[a]@gam[b]+gam[b]@gam[a]-(2*np.eye(4) if a==b else 0)))<1e-12 for a in range(5) for b in range(5))
 b=rg.normal(size=(7,5)); H=np.einsum('ia,ajk->ijk',b,gam);Smat=0
 for i in range(7):
  for j in range(i+1,7):
   Smat+=norm1(H[i]+H[j])+norm1(H[i]-H[j])
 Svec=sum(np.linalg.norm(b[i]+b[j])+np.linalg.norm(b[i]-b[j]) for i in range(7) for j in range(i+1,7))
 assert abs(Smat-4*Svec)<1e-9
 Qmat=Smat*Smat/(2*4*sum(np.trace(H[i]@H[i]).real for i in range(7)))
 Qvec=Svec*Svec/(2*sum(np.dot(x,x) for x in b))
 assert abs(Qmat-Qvec)<1e-8
 print('PASS physical d=4 maximally entangled Clifford 5-generator equals real rank-five value')

print('V30/V31 algebra and all finite consistency checks PASS')
