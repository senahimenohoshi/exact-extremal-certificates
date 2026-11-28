import numpy as np
from scipy.stats import qmc,norm
from scipy.optimize import differential_evolution
import sys,time
I=np.eye(2,dtype=complex);sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(sx,I),np.kron(sy,I),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)])
BASE=np.array([np.eye(4),G[0],G[2],G[4],1j*G[0]@G[1],1j*G[2]@G[3]])
n=int(sys.argv[1]) if len(sys.argv)>1 else 2048
z=norm.ppf(qmc.Sobol(5,scramble=True,seed=2026).random_base2(int(np.log2(n))));u=z/np.linalg.norm(z,axis=1)[:,None];Gam=np.einsum('ni,ijk->njk',u,G)
def V(t):return 1+2*t*t/5-t**4/35 if t<=1 else t+2/(5*t)-1/(35*t**3)
def Ucv(x):
 H=np.einsum('a,aij->ij',x,BASE); lam=np.linalg.eigvalsh(Gam-H); t=np.linalg.norm(x[1:4]);ds=np.linalg.norm(u-np.array([x[1],0,x[2],0,x[3]]),axis=1);
 return V(t)+np.mean(np.abs(lam).sum(axis=1)/4-ds)
for r in [0.3,0.7,1.0,1.25,1.5]:
 def f(y):
  y=np.asarray(y);x=r*y/np.linalg.norm(y)
  return -(Ucv(x)-V(r))
 res=differential_evolution(f,[(-1,1)]*6,maxiter=55,popsize=10,seed=20,polish=True,options={} if False else None) if False else differential_evolution(f,[(-1,1)]*6,maxiter=50,popsize=8,seed=20,polish=True,tol=0.0001)
 print('radial',r,'maxdiff',-res.fun,'direction',np.round(res.x/np.linalg.norm(res.x),7),flush=True)
