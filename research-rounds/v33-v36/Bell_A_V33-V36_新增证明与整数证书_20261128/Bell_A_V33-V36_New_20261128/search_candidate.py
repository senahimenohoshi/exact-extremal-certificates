#!/usr/bin/env python3
"""Optional numerical search only. Final results require verify_new.py.
Example: python search_candidate.py 13 7 30
"""
import argparse
import numpy as np
from scipy.optimize import minimize
parser=argparse.ArgumentParser()
parser.add_argument('n',type=int);parser.add_argument('k',type=int);parser.add_argument('starts',type=int,nargs='?',default=25)
args=parser.parse_args()
n,k=args.n,args.k
rng=np.random.default_rng(20261128)
i,j=np.triu_indices(n,1)
def objective(flat):
 b=flat.reshape(n,k);p=b[:,None,:]+b[None,:,:];m=b[:,None,:]-b[None,:,:]
 npnorm=np.maximum(np.linalg.norm(p,axis=2),1e-12);nmnorm=np.maximum(np.linalg.norm(m,axis=2),1e-12)
 S=np.sum((npnorm+nmnorm)[i,j]);H=np.sum(b*b);Q=S*S/(2*H)
 derivative=np.sum((p/npnorm[:,:,None]+m/nmnorm[:,:,None])*(1-np.eye(n))[:,:,None],axis=1)
 return -Q,(-Q*(2*derivative/S-2*b/H)).ravel()
best=(-float('inf'),None)
for _ in range(args.starts):
 x=rng.normal(size=(n,k));res=minimize(objective,x.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':1000,'ftol':1e-13})
 if -res.fun>best[0]:best=(-res.fun,res.x.reshape(n,k))
print('numerical only',n,k,'score',best[0])
np.savetxt(f'D{n}_rank{k}_candidate.txt',best[1])
