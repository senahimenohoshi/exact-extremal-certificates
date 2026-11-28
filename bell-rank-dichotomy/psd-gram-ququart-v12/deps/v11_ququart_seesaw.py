#!/usr/bin/env python3
"""Exploratory search. Alternating *exact* best responses, state via top Bell eigenvector.
Does not prove global upper bounds or violations without separately certified margins.
"""
import numpy as np, argparse, time
from numpy.linalg import eigh

def signh(C):
    w,U=eigh((C+C.conj().swapaxes(-1,-2))/2)
    return (U*np.where(w>=0.,1.,-1.)[...,None,:])@U.conj().swapaxes(-1,-2)

def roots(n):
    i,j=np.triu_indices(n,1)
    m=2*len(i); R=np.zeros((m,n))
    rr=np.arange(len(i))*2
    R[rr,i]=2**-.5; R[rr,j]=2**-.5
    R[rr+1,i]=2**-.5;R[rr+1,j]=-2**-.5
    return R

def sumK(R,A):
    return np.einsum('ri,rab->iab',R,A)

def Bop(KA,KB):
    # Bell operator sum_i KA_i \otimes KB_i
    return np.einsum('iac,ibd->abcd',KA,KB).reshape(KA.shape[1]*KB.shape[1],-1)

def energy(R,A,B,P):
    # psi=P.ravel(); Bell operator Bop
    KA=sumK(R,A);KB=sumK(R,B)
    return float(np.vdot(P,Bop(KA,KB)@P.reshape(-1)).real)

def optimize(n,d=4,restarts=12,steps=140,seed=123,verbose=True):
    rng=np.random.default_rng(seed+n*13);R=roots(n);m=R.shape[0]
    best=(-1,None)
    for trial in range(restarts):
      A=signh(rng.normal(size=(m,d,d))+1j*rng.normal(size=(m,d,d)))
      B=signh(rng.normal(size=(m,d,d))+1j*rng.normal(size=(m,d,d)))
      P=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));P/=np.linalg.norm(P)
      cur=0
      for it in range(steps):
        KB=sumK(R,B)
        # action on Alice for coefficient G_r = sum R_ri KB_i
        G=np.einsum('ri,iab->rab',R,KB)
        C=np.einsum('ac,rcd,bd->rab',P,G.transpose(0,2,1),P.conj())
        A=signh(C)
        KA=sumK(R,A)
        G=np.einsum('ri,iab->rab',R,KA)
        # For B optimum sign of (P† G P)^T
        C=np.einsum('ac,rab,bd->rcd',P.conj(),G,P).transpose(0,2,1)
        B=signh(C)
        KA=sumK(R,A);KB=sumK(R,B)
        eig,U=eigh(Bop(KA,KB))
        P=U[:,-1].reshape(d,d)
        score=float(eig[-1])
        if abs(score-cur)<1e-9: break
        cur=score
      if score>best[0]:
        best=(score,(A.copy(),B.copy(),P.copy(),trial,it))
      if verbose:print('trial',trial,'n',n,'score',round(score,8),'best',round(best[0],8),'iter',it,flush=True)
    return best

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=20);ap.add_argument('--restarts',type=int,default=8);ap.add_argument('--steps',type=int,default=110)
    o=ap.parse_args(); t=time.monotonic()
    best=optimize(o.n,restarts=o.restarts,steps=o.steps)
    print('best',best[0],'seconds',time.monotonic()-t)
    A,B,P,*_=best[1]
    print('recompute',energy(roots(o.n),A,B,P),'schmidt',np.linalg.svd(P,compute_uv=False))
    np.savez('/mnt/data/v11_ququart_n%d.npz'%o.n,A=A,B=B,P=P,score=best[0])
