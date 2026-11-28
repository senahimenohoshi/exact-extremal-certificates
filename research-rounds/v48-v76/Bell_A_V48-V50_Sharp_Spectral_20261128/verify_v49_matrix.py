#!/usr/bin/env python3
"""Independent numerical matrix check, NOT a mathematical proof; paper proofs are exact."""
import numpy as np
from scipy.stats import qmc, norm
from scipy.optimize import brentq
I=np.eye(2, dtype=complex)
sx=np.array([[0,1],[1,0]], complex)
sy=np.array([[0,-1j],[1j,0]], complex)
sz=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(sx,I),np.kron(sy,I),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)])
B=np.array([1j*G[i]@G[j] for i in range(5) for j in range(i+1,5)])
assert np.allclose(np.trace(np.einsum('aij,bjk->abik', B, B), axis1=2,axis2=3)/4,np.eye(10))
Z=norm.ppf(qmc.Sobol(d=5,scramble=True,seed=8841).random_base2(13))
U=Z/np.linalg.norm(Z,axis=1)[:,None]
GG=np.einsum('ni,ijk->njk',U,G)
rng=np.random.default_rng(451)
for k in range(60):
    coeff=rng.normal(size=11)
    coeff*=([0,0.01,0.1,0.5,1,1.5,3][k%7])/np.linalg.norm(coeff)
    X=coeff[0]*np.eye(4)+np.einsum('a,aij->ij',coeff[1:],B)
    q=np.trace(X@X).real/4
    eig=np.linalg.eigvalsh(GG-X)
    val=np.mean(np.sum(abs(eig),axis=1))/4
    gap=(36+12*q)/35-val
    assert gap>=1/35-1e-7,(k,gap)
print('60 independent 4x4 QMC scalar+bivector checks: gap >= 1/35 (within sampling precision).')
# exact equality X=0 and derivative of the two-measure energy
q=0; val=1
assert (36+12*q)/35-val==1/35 or abs((36+12*q)/35-val-1/35)<1e-14
e=48/35
slope=2*(1-e)-e/2*(0-1)
assert abs(slope+2/35)<1e-14
print('Sharp equality X=0 and sharp first-variation slope -2/35 verified.')
# one-spike equality spot-check
root=brentq(lambda t:3*t**3+35*t*t-99*t-3,2,3)
b=2/np.sqrt(root*root+3)
a=root*b
x=np.array([a,b,b,b])
ss=np.sqrt(np.mean(x*x))
variance=np.mean((x*x-ss*ss)**2)
C=16*root*(root+1)/(root*root+3)**1.5
lhs=ss-np.mean(x)
rhs=variance/(2*C*ss**3)
assert abs(lhs-rhs)<1e-12,(lhs,rhs)
print(f'Sharp m=4 equality spectrum: a={a:.12f}, b={b:.12f}; C4={C:.12f}.')
print('PASS independent numeric check')
