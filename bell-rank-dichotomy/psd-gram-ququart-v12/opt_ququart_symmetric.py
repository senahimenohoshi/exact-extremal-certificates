from pathlib import Path
HERE=Path(__file__).resolve().parent
import numpy as np,sys
from scipy.linalg import expm
sys.path.insert(0,str(HERE/'deps'))
from v11_ququart_seesaw import roots
n=20;d=4
R=roots(n);m=len(R)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex);I=np.eye(2)
G=np.array([np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y),np.kron(Z,Z)])
def signh(H):
 w,V=np.linalg.eigh((H+H.conj().T)/2)
 return (V*(np.where(w>0,1.,-1.)) )@V.conj().T
def Q(K):return np.einsum('iab,iba->',K,K).real/d
def init(b):
 V=np.einsum('ri,ik->rk',R,b)
 V/=np.linalg.norm(V,axis=1)[:,None]
 return np.einsum('rk,kab->rab',V,G)
load=np.load(str(HERE/'rank5_n20_best.npz'));A0=init(load['b'])
print('rank5 lower',load['score'],'MES direct',Q(np.einsum('ri,rab->iab',R,A0)),flush=True)
rng=np.random.default_rng(241)
for trial in range(9):
 A=A0.copy()
 if trial>0:
  eps=(0.03,0.1,0.3,0.8)[(trial-1)%4]
  for r in range(m):
   V=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));H=(V+V.conj().T)/2
   U=expm(1j*eps*H)
   A[r]=U@A[r]@U.conj().T
 K=np.einsum('ri,rab->iab',R,A)
 old=Q(K)
 for sweep in range(30):
  for r in rng.permutation(m):
   h=np.einsum('i,iab->ab',R[r],K)-A[r] # roots norm^2=1
   an=signh(h)
   delta=an-A[r]
   K+=R[r,:,None,None]*delta
   A[r]=an
  q=Q(K)
  if sweep in (0,1,2,5,10,20,29):print('trial',trial,'sweep',sweep,'q',round(q,8),'gain',round(q-old,5),flush=True)
  old=q
 print('FINAL',trial,Q(K),'trace signatures',np.unique(np.rint(np.trace(A,axis1=1,axis2=2).real).astype(int),return_counts=True),flush=True)
 if trial==0 or Q(K)>global_best:
  global_best=Q(K);np.savez(str(HERE/'ququart_best_symmetric_n20.npz'),A=A,score=global_best)
