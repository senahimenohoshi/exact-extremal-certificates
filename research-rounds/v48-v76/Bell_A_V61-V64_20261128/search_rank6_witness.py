import numpy as np
from scipy.optimize import minimize
import json
rng=np.random.default_rng(202611281)
k=6
TARGET=48/35
for K in range(19,27):
 tri=np.triu_indices(K,1)
 def fg(x):
  V=x.reshape(K,k); norms=np.linalg.norm(V,axis=1,keepdims=True);U=V/norms
  D=np.clip(U@U.T,-1,1);i,j=tri;d=D[i,j]
  a=np.maximum(2-2*d,1e-15);b=np.maximum(2+2*d,1e-15)
  E=(K+np.sum(np.sqrt(a)+np.sqrt(b)))/(K*K)
  der=(-1/np.sqrt(a)+1/np.sqrt(b))/(K*K)
  J=np.zeros_like(D);J[i,j]=der;J[j,i]=der
  G=2*J@U;G=(G-np.sum(G*U,axis=1,keepdims=True)*U)/norms
  return -E,-G.ravel()
 best=-1
 for rep in range(12):
  r=minimize(fg,rng.normal(size=(K,k)).ravel(),jac=True,method='L-BFGS-B',options={'maxiter':1500,'gtol':1e-9,'ftol':1e-14})
  val=-r.fun
  if val>best:
   best=val
   V=r.x.reshape(K,k); V=V/np.linalg.norm(V,axis=1,keepdims=True)
   with open(f'/mnt/data/Bell_A_V61-V64_20261128/finite_rank6_{K}.json','w') as f:json.dump({'k':6,'N':K,'vectors':np.rint(V*10**8).astype('int64').tolist(),'floating_value':val},f)
 print(f'k6 N={K} score={best:.12f} vs e5={TARGET:.12f} gap={best-TARGET:+.12f}',flush=True)
