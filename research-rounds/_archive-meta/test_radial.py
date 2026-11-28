import numpy as np
from scipy.stats import qmc,norm
from scipy.optimize import differential_evolution, minimize
import time
I=np.eye(2,dtype=complex);sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(sx,I),np.kron(sy,I),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)])
BASE=np.array([np.eye(4),G[0],G[2],G[4],1j*G[0]@G[1],1j*G[2]@G[3]])
z=norm.ppf(qmc.Sobol(5,scramble=True,seed=2026).random_base2(11));u=z/np.linalg.norm(z,axis=1)[:,None];Gam=np.einsum('ni,ijk->njk',u,G)
def V(t):return 1+2*t*t/5-t**4/35 if t<=1 else t+2/(5*t)-1/(35*t**3)
def U(x):
 H=np.einsum('a,aij->ij',x,BASE); lam=np.linalg.eigvalsh(Gam-H);return np.mean(np.abs(lam).sum(axis=1))/4
rng=np.random.default_rng(420)
mx=(-10,None)
for _ in range(1000):
 x=rng.normal(size=6); x*=rng.uniform(0.2,1.7)/np.linalg.norm(x); z=U(x)-V(np.linalg.norm(x))
 if z>mx[0]: mx=(z,x)
print('largest diff random',mx)
for r in [0.3,0.7,1.,1.25,1.5]:
 def f(y):return -(U(r*y/np.linalg.norm(y))-V(r))
 res=differential_evolution(f,[(-1,1)]*6,maxiter=20,popsize=8,seed=9,polish=False)
 print('radial',r,'max-U-minus-V',-res.fun,'unit direction',res.x/np.linalg.norm(res.x),flush=True)
