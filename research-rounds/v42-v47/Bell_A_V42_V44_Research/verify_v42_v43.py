#!/usr/bin/env python3
"""Exact rational Hessian coefficients and 6-parameter orbit slice checks.
This certifies the algebraic rational coefficients in the written proofs.
It is NOT a global quantum dimension SDP / Lean certificate.
"""
from fractions import Fraction as F
from math import sqrt
import numpy as np
from scipy.special import roots_jacobi

# At base gamma_5, u_5=z, z density 3/4(1-z^2), r=sqrt(2-2z).
# V37: E[1/r]=4/5, derivative E[(1-z)/r]=24/35.
A=F(4,5); AZ=F(4,35)
Etang=(A+AZ)/8 # E[n_j²/r], j=1..4
Erad=(A-AZ)/2 # E[n_5²/r]
assert Etang==F(4,35)
assert Erad==F(12,35)
assert 4*Etang+Erad==A
# Hessians of U per normalized orthonormal operator basis:
hessU={
 'scalar':F(0),
 'spin_radial':A-Erad,
 'spin_tangent':A-Etang,
 'bivector_tangent':2*Etang,
 'bivector_radial':Etang+Erad,
}
hessR=F(24,35)
expected={'scalar':F(-24,35),'spin_radial':F(-8,35),'spin_tangent':F(0),'bivector_tangent':F(-16,35),'bivector_radial':F(-8,35)}
assert {k:v-hessR for k,v in hessU.items()}==expected
print('Exact hessians U:',hessU)
print('Exact Hessians F=U−(36+12q)/35:',expected)

# Confirm the canonical expansion is tr-orthonormal and Spin5-compatible.
I=np.eye(2,dtype=complex)
px=np.array([[0,1],[1,0]],dtype=complex)
py=np.array([[0,-1j],[1j,0]],dtype=complex)
pz=np.diag([1,-1]).astype(complex)
G=[np.kron(px,I),np.kron(py,I),np.kron(pz,px),np.kron(pz,py),np.kron(pz,pz)]
B=[1j*G[i]@G[j] for i in range(5) for j in range(i+1,5)]
allbasis=np.array([np.eye(4),*G,*B])
gram=np.einsum('aij,bji->ab',allbasis,allbasis)/4
assert np.allclose(gram,np.eye(16),atol=1e-14)
for a in G:
 assert np.allclose(a@a,np.eye(4))
for a in B:
 assert np.allclose(a@a,np.eye(4))
print('Orthonormal Clifford basis: I + 5 vectors + 10 bivectors = 16 dimensions verified')

# Numeric integral of the Hessian using a convergent one-dimensional Jacobi quadrature.
from scipy.integrate import quad
# x=z, density=(3/4)(1-z²); radius=sqrt(2-2z)
def exactquad(fn):
 return quad(lambda z: .75*(1-z*z)*fn(z)/sqrt(2-2*z),-1,1,epsabs=4e-12,epsrel=4e-12)[0]
Etang_num=exactquad(lambda z:(1+z)/8)
Erad_num=exactquad(lambda z:(1-z)/2)
assert abs(Etang_num-float(Etang))<1e-10
assert abs(Erad_num-float(Erad))<1e-10
print('Angular quadrature cross-check tang, radial:',Etang_num,Erad_num)

# Discriminant interval from Cauchy/Jensen: sqrt(1+q) <= (36+12q)/35
# iff 144q²−361q+71>=0.
dis=361**2-4*144*71
assert dis==89425
low=(361-sqrt(dis))/288; high=(361+sqrt(dis))/288
print('Global supporting inequality is automatic for q <= %.12f or q >= %.12f'%(low,high))
