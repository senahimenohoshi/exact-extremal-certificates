import sys,numpy as np
sys.path.insert(0,'/mnt/data/bell_v11/search')
from v11_ququart_seesaw import signh,sumK,Bop
from numpy.linalg import eigh
rng=np.random.default_rng(144)

def run(R,d=4,full=True,loops=100,restarts=20):
 m,n=R.shape;best=-1;bestsv=None
 for trial in range(restarts):
  A=signh(rng.normal(size=(m,d,d))+1j*rng.normal(size=(m,d,d)))
  B=signh(rng.normal(size=(m,d,d))+1j*rng.normal(size=(m,d,d)))
  if full:
   P=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));P/=np.linalg.norm(P)
  else:P=np.eye(d)/np.sqrt(d)
  for it in range(loops):
   KB=sumK(R,B);G=np.einsum('ri,iab->rab',R,KB)
   C=np.einsum('ac,rcd,bd->rab',P,G.transpose(0,2,1),P.conj())
   A=signh(C)
   KA=sumK(R,A);G=np.einsum('ri,iab->rab',R,KA)
   C=np.einsum('ac,rab,bd->rcd',P.conj(),G,P).transpose(0,2,1)
   B=signh(C)
   if full:
    evals,U=eigh(Bop(sumK(R,A),sumK(R,B)))
    P=U[:,-1].reshape(d,d)
   else:
    P=np.eye(d)/np.sqrt(d)
  score=np.vdot(P,Bop(sumK(R,A),sumK(R,B))@P.ravel()).real
  if score>best:
   best=score;bestsv=np.linalg.svd(P,compute_uv=False)
 return best,bestsv

for idx in range(5):
 R=rng.normal(size=(10,5))
 a,sv=run(R,full=True,restarts=15)
 b,_=run(R,full=False,restarts=15)
 print(idx,'full',round(a,5),'mes',round(b,5),'gap',round(a-b,6),'schmidt',np.round(sv,4),flush=True)
