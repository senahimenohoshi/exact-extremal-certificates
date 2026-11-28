import numpy as np
from scipy.optimize import minimize
from math import sqrt, pi
import time, json
k=5
rng=np.random.default_rng(20261128)
K=28
n_triu=np.triu_indices(K,1)

def fun_grad(x):
    V=x.reshape(K,k)
    norms=np.linalg.norm(V,axis=1,keepdims=True)
    U=V/norms
    D=np.clip(U@U.T,-1,1)
    i,j=n_triu
    d=D[i,j]
    delta1=np.maximum(2-2*d,1e-15)
    delta2=np.maximum(2+2*d,1e-15)
    energy=(K+2*np.sum((np.sqrt(delta1)+np.sqrt(delta2))/2))/(K*K)
    coeff=(-1/np.sqrt(delta1)+1/np.sqrt(delta2)) / (K*K)
    derivatives=np.zeros_like(D)
    derivatives[i,j]=coeff
    derivatives[j,i]=coeff
    G=derivatives@U *2 # twice from normalized dot interactions
    G=(G-np.sum(G*U,axis=1,keepdims=True)*U)/norms
    return -energy,-G.ravel()

best=-1
for rep in range(12):
    initial=rng.normal(size=(K,k))
    result=minimize(fun_grad,initial.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':1000,'ftol':1e-14,'gtol':1e-9})
    value=-result.fun
    print(rep,result.nit,result.success,value,'margin',value-64/(15*pi),flush=True)
    if value>best:
        best=value
        u=result.x.reshape(K,k)
        u=u/np.linalg.norm(u,axis=1,keepdims=True)
        pts=np.rint(u*1000000).astype(int)
        with open('/mnt/data/Bell_A_V61-V64_20261128/finite_28_witness.json','w') as f: json.dump({'k':k,'N':K,'vectors':pts.tolist(),'floating_value':value},f,indent=1)
