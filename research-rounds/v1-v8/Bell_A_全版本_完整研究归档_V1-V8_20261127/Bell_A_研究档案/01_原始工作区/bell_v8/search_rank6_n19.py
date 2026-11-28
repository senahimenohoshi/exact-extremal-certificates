#!/usr/bin/env python3
"""Exploratory search only: returns a feasible lower bound, never an upper bound."""
import numpy as np
from scipy.optimize import minimize
from pathlib import Path
import sys
sys.path.insert(0,'/mnt/data/bell_v7')
from optimize_k6 import energy
n,k=19,6
rg=np.random.default_rng(20261127)
best_v=-np.inf; best_B=None
base=Path('/mnt/data/bell_v8/rank6_n19_candidate.npz')
if base.exists():
    x=np.load(base)['B']; f,_=energy(x); best_v=f*f/2;best_B=x
for trial in range(110):
    if best_B is not None and trial % 3 == 0:
        scale=(0.05+0.5*rg.random())*np.linalg.norm(best_B)/np.sqrt(n*k)
        x=best_B+rg.normal(0,scale,size=(n,k))
    else:
        x=rg.normal(size=(n,k))
    def obj(z):
        f,g=energy(z.reshape(n,k))
        return -f,-g.ravel()
    res=minimize(obj,x.ravel(),method='L-BFGS-B',jac=True,options={'maxiter':275,'ftol':1e-12})
    if np.isfinite(res.fun):
        f=-res.fun;v=f*f/2
        if v>best_v:
            best_v=v;best_B=res.x.reshape(n,k).copy()
            print('improvement trial',trial,'best',best_v,'gap to L19',best_v-5964,flush=True)
    if best_v>5964:
        print('POTENTIAL RANK SIX VIOLATION! NEED RATIONAL CERTIFICATE!')
        break
print('BEST',best_v, 'GAP',best_v-5964)
if best_B is not None:np.savez('/mnt/data/bell_v8/rank6_n19_lbfgs_candidate.npz',B=best_B,score=best_v)
