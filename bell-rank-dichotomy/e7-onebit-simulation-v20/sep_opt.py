import numpy as np
from pathlib import Path
from scipy.optimize import linprog
D=np.load(Path(__file__).with_name('orbits.npz'));oi=D['orbit_idx'];f=D['factor'];G=D['G'];K=8
W=np.stack([np.where(oi==k,f,0) / np.sum(oi==k) for k in range(K)])
target=np.einsum('kij,ij->k',W,G)
arr=np.load(Path(__file__).with_name('all_vertices.npz'))['V']
res=linprog(np.r_[-target,1],A_ub=np.c_[arr,-np.ones(len(arr))],b_ub=np.zeros(len(arr)),bounds=[(-1,1)]*K+[(None,None)],method='highs')
x=res.x[:K];C=np.einsum('k,kij->ij',x,W)
q=np.sum(C*G)
print('x',x,'Qroot',q,'Lbest pool',res.x[-1],flush=True)
rg=np.random.default_rng(4129)

def loc(b,steps=100):
 b=b.copy()
 for it in range(steps):
  z=C@b.T
  msg=(np.abs(z[:,1])>np.abs(z[:,0])).astype(int)
  a=np.where(z[np.arange(62),msg]>=0,1,-1)
  bb=b.copy()
  for k in (0,1):
    zz=C.T@(a*(msg==k))
    bb[k]=np.where(zz>=0,1,-1)
  if np.array_equal(bb,b):break
  b=bb
 z=C@b.T
 return float(np.maximum(abs(z[:,0]),abs(z[:,1])).sum()),b
best=-1
for i in range(15000):
 b=rg.choice([-1,1],size=(2,62));v,b=loc(b)
 if v>best+1e-8: best=v;bs=b;print('best',i,v,'Qroot-gap',q-v,flush=True)
 if best>q+1e-8:break
np.savez(Path(__file__).with_name('sep_candidate.npz'),x=x, C=C, G=G, b=bs,q=q,best=best)
