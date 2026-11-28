from pathlib import Path
WORKDIR=Path(__file__).resolve().parent
import numpy as np, sys, argparse, time
from scipy.optimize import minimize
p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=20);p.add_argument('--reps',type=int,default=6);p.add_argument('--iters',type=int,default=350);p.add_argument('--cycles',type=int,default=5);p.add_argument('--seed',type=int,default=42424);a=p.parse_args()
n=a.n; rng=np.random.default_rng(a.seed);d=4
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(x,y) for x in [I,X,Y,Z] for y in [I,X,Y,Z]])
ii,jj=np.triu_indices(n,1)

def valgrad(b,p):
 b=b.reshape(n,16);H=np.einsum('ia,ajk->ijk',b,G,optimize=True)
 Plus=H[ii]+H[jj];Minus=H[ii]-H[jj]
 P=np.concatenate((Plus,Minus))
 ev,U=np.linalg.eigh(P);sign=np.sign(ev)
 S=float(np.abs(ev).sum())
 lamb=np.sqrt(p);weight=(1./lamb)[:,None]*(1./lamb)[None,:]
 J=float(np.einsum('iab,iab,ab->',H,H.conj(),weight).real)
 v=S/np.sqrt(2*J)
 SG=(U*sign[:,None,:])@U.conj().transpose(0,2,1)
 T=np.zeros_like(H);nn=len(ii)
 np.add.at(T,ii,SG[:nn]+SG[nn:]);np.add.at(T,jj,SG[:nn]-SG[nn:])
 db=np.einsum('ijk,akj->ia',T,G,optimize=True).real
 jGrad=2*np.einsum('iab,ab,abi->ia',H,weight,G.transpose(1,2,0),optimize=True).real if False else 2*np.einsum('iab,ab,cba->ic',H,weight,G,optimize=True).real
 grad=(db-S/(2*J)*jGrad)/np.sqrt(2*J)
 return -v,-grad.ravel(),S,J,H

def optp(H,p):
 HH=np.einsum('iab,iab->ab',H,H.conj()).real
 def Jgrad(p):
  inv=1/np.sqrt(p)
  J=float(np.sum(HH*inv[:,None]*inv[None,:]))
  grad=-np.sum(HH*inv[None,:],axis=1)*p**(-1.5)
  return J,grad
 res=minimize(Jgrad,p,method='SLSQP',jac=True,bounds=[(1e-8,1)]*d,constraints=[{'type':'eq','fun':lambda p:p.sum()-1,'jac':lambda p:np.ones_like(p)}],options={'maxiter':300,'ftol':1e-11})
 return res.x,res.success

for tr in range(a.reps):
 if tr==0 and n==20:
  b=np.zeros((n,16));b[:,[4,8,13,14,15]]=np.load(WORKDIR/'rank5_n20_best.npz')['b']; p0=np.ones(d)/d
 elif tr==1:
  b=np.load(WORKDIR/f'best_n{n}.npz')['b'].copy();p0=np.ones(d)/d
 else:
  b=rng.normal(size=(n,16));p0=rng.dirichlet(np.ones(d)*((1,3,0.3,1)[tr%4]))
 if tr%2 and tr>1:
  b[:,0:]=b[:,0:]*0.3
 pcur=p0
 for cy in range(a.cycles):
  def calc(x):
   v,g,*_=valgrad(x,pcur)
   return v,g
  op=minimize(calc,b.ravel(),method='L-BFGS-B',jac=True,options={'maxiter':a.iters,'ftol':1e-12,'gtol':1e-7})
  b=op.x.reshape(n,16)
  oldv=valgrad(b,pcur)[0]**2
  pcur,_=optp(valgrad(b,pcur)[-1],pcur)
  q=valgrad(b,pcur)[0]**2
  print('trial',tr,'cycle',cy,'old',round(oldv,8),'q',round(q,8),'p',np.round(np.sort(pcur),6),'nit',op.nit,flush=True)
  if tr==0 and cy==0: best=0
  if q>best:
   best=q; np.savez(WORKDIR/f'full_state_n{n}.npz',b=b,p=pcur,q=q)
