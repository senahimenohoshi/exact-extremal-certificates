#!/usr/bin/env python3
"""V44 symbolic Casimir coefficients, explicit variance identity and upper bound."""
import numpy as np
from scipy.integrate import quad
from scipy.stats import qmc,norm
I=np.eye(2, dtype=complex); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]],complex); Z=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y),np.kron(Z,Z)])
W=np.array([1j*G[i]@G[j] for i in range(5) for j in range(i+1,5)])
basis=np.array([np.eye(4),*G,*W]); rng=np.random.default_rng(42)

# Each generator coefficient (b, vector, bivector) has its predicted N_i norm
for case in range(60):
 a=rng.normal(size=16); H=np.einsum('a,aij->ij',a,basis)
 b=a[0]; v=a[1:6]; w=a[6:]
 q=np.trace(H@H).real/4
 M=H@H-q*np.eye(4)
 n=(G@H+H@G)-2*v[:,None,None]*np.eye(4)
 casimir=np.sum(np.einsum('nij,nji->n',n,n).real)/4
 prediction=20*b*b+12*np.sum(w*w)
 assert abs(casimir-prediction)<1e-8, (casimir,prediction)
 mass=np.trace(M@M).real/4+casimir/5
 assert mass>=-1e-8
 if case==0:
  print('Casimir mass:',casimir,'prediction:',prediction,'total spectral variance:',mass)

# Exact moment identity using a finite spherical 2-design S4= ±e_j with weights 1/10;
# valid because the squared variance polynomial has degree <=2 in u.
for case in range(100):
 a=rng.normal(size=16); H=np.einsum('a,aij->ij',a,basis)
 q=np.trace(H@H).real/4; v=a[1:6];b=a[0];w=a[6:]
 M=H@H-q*np.eye(4)
 predicted=(np.trace(M@M).real/4 + 4*b*b+12*np.sum(w*w)/5)
 sumvar=0
 for g in G:
  for sg in [g,-g]:
   L=sg-H
   s2=np.trace(L@L).real/4
   err=L@L-s2*np.eye(4)
   sumvar+=np.trace(err@err).real/4/10
 assert abs(sumvar-predicted)<2e-9,(sumvar,predicted)
print('100 random Hermitian X: exact degree-2 spherical-design mass identity passed')

# Check global upper bound against empirical sphere averages.
N=2**12
u=norm.ppf(qmc.Sobol(5,scramble=True,seed=442).random_base2(12)); u/=np.linalg.norm(u,axis=1)[:,None]
GU=np.einsum('ni,ijk->njk',u,G)
for case in range(25):
 a=rng.normal(size=16); a*=rng.uniform(.15,2)/np.linalg.norm(a)
 H=np.einsum('a,aij->ij',a,basis)
 q=np.trace(H@H).real/4;v=a[1:6];b=a[0];w=a[6:];t=np.linalg.norm(v)
 M=H@H-q*np.eye(4)
 mass=np.trace(M@M).real/4+4*b*b+12*np.sum(w*w)/5
 E_s=quad(lambda z:.75*(1-z*z)*np.sqrt(1+q-2*t*z),-1,1,epsabs=1e-12)[0]
 upper=E_s-mass/(18*(1+q+2*t)**1.5)
 emp=np.mean(np.sum(abs(np.linalg.eigvalsh(GU-H)),axis=1))/4
 assert emp < upper+2e-4,(case,emp,upper)
print('25 QMC cross-checks: global variance upper bound consistent with direct matrix norm integration')
