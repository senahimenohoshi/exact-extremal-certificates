#!/usr/bin/env python3
"""Independent optimizations of finite projective distance energy.
Correctly differentiates each unordered pair exactly once; numerical hints only.
"""
import numpy as np
from scipy.optimize import minimize
import time, json, sys
import scipy.special as sp

def fg(raw,N,d):
    X=raw.reshape(N,d); norms=np.maximum(np.linalg.norm(X,axis=1,keepdims=True),1e-100)
    U=X/norms
    Z=np.clip(U@U.T,-1,1)
    a,b=np.triu_indices(N,1); z=Z[a,b]
    minus=np.maximum(2-2*z,1e-24); plus=np.maximum(2+2*z,1e-24)
    ev=(N+np.sqrt(minus).sum()+np.sqrt(plus).sum())/(N*N)
    deriv=(-1/np.sqrt(minus)+1/np.sqrt(plus))/(N*N)
    J=np.zeros((N,N));J[a,b]=deriv;J[b,a]=deriv
    G=J@U
    G=(G-U*np.sum(G*U,axis=1,keepdims=True))/norms
    return -ev, -G.ravel()

def optimize(N,d,reps,seed):
    rng=np.random.default_rng(seed)
    best=-float('inf');records=[]
    for rep in range(reps):
        initial=rng.normal(size=(N,d)); initial/=np.linalg.norm(initial,axis=1,keepdims=True)
        res=minimize(lambda x:fg(x,N,d),initial.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':1400,'maxls':30,'ftol':2.2e-16,'gtol':1e-10})
        val=-res.fun
        records.append(val)
        if val>best:
            best=val; X=res.x.reshape(N,d);X=X/np.linalg.norm(X,axis=1,keepdims=True)
            np.save(f'/mnt/data/Bell_A_V68plus_20261128/critical_N{N}_d{d}_best.npy',X)
            print('NEW BEST',N,d,rep,format(best,'.14f'),flush=True)
    return best,sorted(records,reverse=True)[:6]

if __name__=='__main__':
    tests=[(7,4,100),(12,5,160),(19,6,120),(13,5,20),(20,6,20)]
    t=time.time();out=[]
    for N,d,reps in tests:
        best,top=optimize(N,d,reps,20261128+1000*N+d)
        ref={4:4/3,5:64/(15*np.pi),6:48/35}[d]
        row=dict(N=N,d=d,runs=reps,best=best,reference=ref,gap=best-ref,top=top)
        out.append(row)
        print('DONE',row,'elapsed=',time.time()-t,flush=True)
    with open('/mnt/data/Bell_A_V68plus_20261128/critical_optimization.json','w') as f:json.dump(out,f,indent=2)
