import numpy as np
from scipy.stats import unitary_group
rng=np.random.default_rng(87464)
d=4;N=15000
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(x,y) for x in [I,X,Y,Z] for y in [I,X,Y,Z]])
P=np.diag([1,1,-1,-1])
T=np.diag([1,-1,-1,-1])
B=np.diag([1,-1,1,-1])

# Haar random eigenbasis for fixed eigenvalues
u=unitary_group.rvs(dim=4, size=2*N, random_state=rng)
# Eigenvalue fixed signatures
for name,z in [('balanced',P),('unbalanced',T),('random_spectrum',None),('gauss_traceless',None),('clifford5',None),('mix5two',None)]:
 if name in ('balanced','unbalanced'):
  spec=np.diag(z).astype(float);spec*=2/np.linalg.norm(spec)
  A=(u[:N]*spec[None,None,:]) @u[:N].conj().transpose(0,2,1)
  C=(u[N:]*spec[None,None,:]) @u[N:].conj().transpose(0,2,1)
 elif name in ('random_spectrum','gauss_traceless'):
  k=16 if name=='random_spectrum' else 15
  c=rng.normal(size=(2*N,k));c/=np.linalg.norm(c,axis=1)[:,None]
  arr=G if name=='random_spectrum' else G[1:]
  H=np.einsum('ia,ajk->ijk',c,arr)
  A,C=H[:N],H[N:]
 elif name in ('clifford5','mix5two'):
  z=rng.normal(size=(2*N,5));z/=np.linalg.norm(z,axis=1)[:,None]
  cl=G[[4,8,13,14,15]]
  A,C=np.einsum('ia,ajk->ijk',z[:N],cl),np.einsum('ia,ajk->ijk',z[N:],cl)
  if name=='mix5two':
   W=unitary_group.rvs(dim=4,random_state=rng)
   mask=rng.random(N)<0.5
   A[mask]=W@A[mask]@W.conj().T
   mask=rng.random(N)<0.5
   C[mask]=W@C[mask]@W.conj().T
 gap=A-C
 dd=np.abs(np.linalg.eigvalsh(gap)).sum(axis=1)
 moment=dd.mean();coef=moment**2/32
 print(name,'mean trace distance',round(moment,8),'coefficient',round(coef,8),'diff from classical',round(coef-2*np.sqrt(2)/3,8),'SE',round(dd.std()/np.sqrt(N),6),flush=True)
