from pathlib import Path
HERE=Path(__file__).resolve().parent
"""Non-certifying exploratory seesaw, seeded by optimized 5-gamma ququart strategy."""
import numpy as np,sys
sys.path.insert(0,str(HERE/'deps'))
from v11_ququart_seesaw import roots,signh,sumK,Bop,energy
from scipy.linalg import expm
n=20; d=4; R=roots(n); m=R.shape[0]
A0=np.load(str(HERE/'ququart_best_symmetric_n20.npz'))['A']
rng=np.random.default_rng(33)
for trial in range(4):
 A=A0.copy();B=A0.transpose(0,2,1).copy();P=np.eye(d,dtype=complex)/np.sqrt(d)
 if trial>0:
  eps=[0,.03,.12,.4][trial]
  for r in range(m):
   H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));H=(H+H.conj().T)/2
   U=expm(1j*eps*H)
   A[r]=U@A[r]@U.conj().T
   H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));H=(H+H.conj().T)/2
   U=expm(1j*eps*H)
   B[r]=U@B[r]@U.conj().T
 score=energy(R,A,B,P)
 print('trial',trial,'initial',score,flush=True)
 for it in range(32):
  KB=sumK(R,B);G=np.einsum('ri,iab->rab',R,KB)
  C=np.einsum('ac,rcd,bd->rab',P,G.transpose(0,2,1),P.conj())
  A=signh(C)
  KA=sumK(R,A);G=np.einsum('ri,iab->rab',R,KA)
  C=np.einsum('ac,rab,bd->rcd',P.conj(),G,P).transpose(0,2,1)
  B=signh(C)
  KA=sumK(R,A);KB=sumK(R,B)
  vals,V=np.linalg.eigh(Bop(KA,KB));P=V[:,-1].reshape(d,d)
  if it in (0,1,4,12,31):print('iter',it,'Bell',round(vals[-1],9),'schmidt',np.round(np.linalg.svd(P,compute_uv=False),6),flush=True)
 print('FINAL',trial,float(vals[-1]),flush=True)
