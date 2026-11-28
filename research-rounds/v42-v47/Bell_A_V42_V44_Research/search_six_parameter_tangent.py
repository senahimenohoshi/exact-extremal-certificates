#!/usr/bin/env python3
"""Numerical exploration ONLY of V43 six parameter canonical slice.
Control variate subtracts exact Euclidean Clifford sphere potential to reduce QMC noise.
No search result is a rigorous certificate without interval validation.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm,qmc
import sys,time
I=np.eye(2, dtype=complex); sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(sx,I),np.kron(sy,I),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)])
BASE=np.array([np.eye(4),G[0],G[2],G[4],1j*G[0]@G[1],1j*G[2]@G[3]])
# parameters: b, p, s, r, a, c
n=int(sys.argv[1]) if len(sys.argv)>1 else 4096
seed=int(sys.argv[2]) if len(sys.argv)>2 else 77
assert n & (n-1)==0
z=norm.ppf(qmc.Sobol(5,scramble=True,seed=seed).random_base2(int(np.log2(n))))
u=z/np.linalg.norm(z,axis=1)[:,None]
Gam=np.einsum('ni,ijk->njk',u,G)


def V(t):
 if t<=1:
  return 1+2*t*t/5-t**4/35, 4*t/5-4*t**3/35
 return t+2/(5*t)-1/(35*t**3), 1-2/(5*t*t)+3/(35*t**4)

nev=0
def value_grad(x):
 global nev
 nev+=1
 H=np.einsum('a,aij->ij',x,BASE)
 lam, vec=np.linalg.eigh(Gam-H)
 nuclear=np.mean(np.sum(np.abs(lam),axis=1))/4
 signs=np.sign(lam)
 S=np.einsum('nik,nk,njk->nij',vec,signs,vec.conj())
 grad=-np.einsum('nij,aji->a',S,BASE).real/(4*n)
 # corrected by analytic Clifford spin sphere mean
 v=np.array([x[1],0,x[2],0,x[3]])
 t=np.linalg.norm(v)
 ds=np.linalg.norm(u-v,axis=1)
 vV,vVp=V(t)
 delta=(np.sum(np.abs(lam),axis=1)/4-ds).mean()
 F=vV+delta-(36+12*x@x)/35
 correction=( (v-u)/ds[:,None]).mean(axis=0)
 # Original derivative grad from direct norm, plus replacement analytic-V derivative, remove sampled Euclidean mean derivative
 grad[1:4]+=vVp*np.array([x[1],x[2],x[3]])/max(t,1e-15)-correction[[0,2,4]]
 grad-=24*x/35
 return -F, -grad

starts=[
 [0,0,0,1,0,0],
 [0,0.3,0.4,0.8,0.2,0.3],
 [0.2,0.8,0.1,0.2,0.5,0.1],
 [0.1,0.5,0.5,0.4,0.6,0.3],
 [0.4,0.5,0.5,0.3,0.2,0.3],
 [0,0,0,0,1,1],
]
print('n',n,'seed',seed,'at Clifford gamma:',value_grad(np.array(starts[0],float))[0],flush=True)
for i,x0 in enumerate(starts):
 start=time.time()
 res=minimize(value_grad,np.array(x0,float),jac=True,method='L-BFGS-B',options={'maxiter':85,'ftol':1e-12,'gtol':2e-8})
 print('start',i,'F-max',-res.fun,'x',np.round(res.x,6),'norm',np.linalg.norm(res.x),'iter',res.nit,'calls',nev,'time',round(time.time()-start,2),flush=True)
