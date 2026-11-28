from pathlib import Path
WORKDIR=Path(__file__).resolve().parent
import numpy as np
from scipy.optimize import minimize
import sys,time,argparse
p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=20);p.add_argument('--reps',type=int,default=10);p.add_argument('--maxiter',type=int,default=250);p.add_argument('--seed',type=int,default=1127);a=p.parse_args()
n=a.n; rng=np.random.default_rng(a.seed); d=4
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(x,y) for x in [I,X,Y,Z] for y in [I,X,Y,Z]])
assert np.allclose(np.einsum('aij,bji->ab',G,G).real/4,np.eye(16))
ii,jj=np.triu_indices(n,1)
count=0
# j is dimension of span of Hermitian matrices (allow all)
def score(x,grad=True):
 global count
 b=x.reshape(n,16)
 H=np.einsum('ia,ajk->ijk',b,G,optimize=True)
 plus=H[ii]+H[jj]; minus=H[ii]-H[jj]
 P=np.concatenate((plus,minus),axis=0)
 ev,U=np.linalg.eigh(P)
 S=float(np.abs(ev).sum())
 norm=float(np.sum(b*b))
 # Q = S²/(32 sum b²), but optimized sqrt Q = S/sqrt(32 sum b²)
 fun=S/np.sqrt(32*norm)
 if not grad:return fun*fun
 signes=np.sign(ev)
 SG=(U*signes[:,None,:])@U.conj().transpose(0,2,1)
 grad_mat=np.zeros_like(H)
 h=len(ii)
 np.add.at(grad_mat,ii,SG[:h]+SG[h:]);np.add.at(grad_mat,jj,SG[:h]-SG[h:])
 db=np.einsum('ijk,akj->ia',grad_mat,G,optimize=True).real
 g=(db-S/norm*b)/np.sqrt(32*norm)
 count+=1
 return -fun,-g.ravel()
init=[]
if n==20:
 try:
  z=np.load(WORKDIR/'rank5_n20_best.npz')['b']
  # clifford5 correspond to XI,YI,ZX,ZY,ZZ in G list: G[4],G[8],G[13],G[14],G[15]
  inds=[4,8,13,14,15]
  for eps in (0,0.03,0.1,0.3,0.8):
   bb=np.zeros((n,16));bb[:,inds]=z;bb=bb+eps*rng.normal(size=(n,16))
   init.append(bb)
 except Exception as e:print('baseline failed',e)
for _ in range(a.reps):init.append(rng.normal(size=(n,16)))
best=-1
for k,b in enumerate(init):
 start=time.time();count=0
 opt=minimize(score,b.ravel(),method='L-BFGS-B',jac=True,options={'maxiter':a.maxiter,'ftol':1e-12,'gtol':1e-7,'maxls':20})
 val=score(opt.x,False)
 if val>best:
  best=val;np.savez(WORKDIR/('best_n'+str(n)+'.npz'),b=opt.x.reshape(n,16),q=best)
 print('trial',k,'score',format(val,'.10f'),'best',format(best,'.10f'),'nits',opt.nit,'calls',count,'seconds',round(time.time()-start,1),flush=True)
