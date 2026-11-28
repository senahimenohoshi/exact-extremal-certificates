import numpy as np
from scipy.optimize import minimize
from math import pi
import json
rng=np.random.default_rng(20471128)
TARGET=64/(15*pi)
for K in range(10,19):
    k=5
    tri=np.triu_indices(K,1)
    def fun_grad(x):
        V=x.reshape(K,k)
        norms=np.linalg.norm(V,axis=1,keepdims=True)
        U=V/norms
        D=np.clip(U@U.T,-1,1)
        i,j=tri; d=D[i,j]
        l1=np.maximum(2-2*d,1e-15);l2=np.maximum(2+2*d,1e-15)
        E=(K+np.sum(np.sqrt(l1)+np.sqrt(l2)))/K**2
        grad_d=(-1/np.sqrt(l1)+1/np.sqrt(l2))/K**2
        jacD=np.zeros_like(D);jacD[i,j]=grad_d;jacD[j,i]=grad_d
        G=2*jacD@U
        G=(G-np.sum(G*U,axis=1,keepdims=True)*U)/norms
        return -E,-G.ravel()
    best=-1
    for rep in range(14):
        V=rng.normal(size=(K,k))
        res=minimize(fun_grad,V.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':1200,'ftol':1e-14,'gtol':1e-9})
        val=-res.fun
        if val>best:
            best=val
            U=res.x.reshape(K,k);U=U/np.linalg.norm(U,axis=1,keepdims=True)
            pts=np.rint(U*10**8).astype('int64')
            with open(f'/mnt/data/Bell_A_V61-V64_20261128/finite_{K}_witness.json','w') as f: json.dump({'k':5,'N':K,'vectors':pts.tolist(),'floating_value':val},f)
    print(f'N={K}: score={best:.12f} gap={best-TARGET:+.12f}',flush=True)
