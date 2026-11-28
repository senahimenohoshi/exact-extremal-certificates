#!/usr/bin/env python3
"""Exploratory only: seesaw over arbitrary Hermitian dichotomic ququart observables
and real Schmidt coefficients. This DOES NOT certify upper bounds or no-go.
"""
import numpy as np, time
from numpy.linalg import eigh

def signh(C):
    ev,U=np.linalg.eigh(C)
    return (U*np.where(ev[...,None,:]>=0,1.,-1.))@U.conj().swapaxes(-1,-2)

def roots(n):
    i,j=np.triu_indices(n,1)
    R=np.zeros((2*len(i),n))
    for c,(a,b) in enumerate(zip(i,j)):
        R[2*c,a]=2**-.5;R[2*c,b]=2**-.5
        R[2*c+1,a]=2**-.5;R[2*c+1,b]=-2**-.5
    return R

def generate(n,d,rng):
    H=rng.standard_normal((n,d,d))+1j*rng.standard_normal((n,d,d))
    H=(H+H.conj().swapaxes(1,2))/2
    return H

def calc(A,B,D,R):
    ka=np.einsum('ri,rab->iab',R,A)
    kb=np.einsum('ri,rab->iab',R,B)
    return np.einsum('a,iab,b,iab->',D,ka,D,kb).real

def run(n,d=4,restarts=20,steps=110,seed=9):
    R=roots(n);m=len(R);rng=np.random.default_rng(seed+n*100+d)
    best=(-1,None)
    for q in range(restarts):
        if q==0: D=np.ones(d)/np.sqrt(d)
        else:
            D=np.abs(rng.standard_normal(d));D/=np.linalg.norm(D)
        A=signh(generate(m,d,rng));B=signh(generate(m,d,rng))
        for it in range(steps):
            KA=np.einsum('ri,rab->iab',R,A)
            RB=np.einsum('ri,iab->rab',R,KA)
            C=(D[:,None]*RB.swapaxes(-1,-2))*D[None,:]
            B=signh(C)
            KB=np.einsum('ri,rab->iab',R,B)
            RA=np.einsum('ri,iab->rab',R,KB)
            CA=(D[:,None]*RA.swapaxes(-1,-2))*D[None,:]
            A=signh(CA)
            if (it+1)%6==0:
                # Bell operator on 4x4, optimize real Schmidt state
                KA=np.einsum('ri,rab->iab',R,A)
                KB=np.einsum('ri,rab->iab',R,B)
                G=np.einsum('iab,ibc->ac',KA,KB.transpose(0,2,1)) if False else None
                # H_ij = sum_l KA_l[i,j]*KB_l[i,j] = <ii|Bell|jj>
                H=np.einsum('iab,iab->ab',KA,KB)
                H=(H+H.conj().T)/2
                val,vec=eigh(H)
                new_D=np.real(vec[:,-1]);new_D/=np.linalg.norm(new_D)
                # convert signs in D to one party's local basis
                signs=np.where(new_D>=0,1.,-1.)
                A=signs[None,:,None]*A*signs[None,None,:]
                D=np.abs(new_D)
        score=calc(A,B,D,R)
        if score>best[0]: best=(score,(A.copy(),B.copy(),D.copy()))
    return best

if __name__=='__main__':
 for n in [13,20,28]:
    start=time.monotonic(); z=run(n,restarts=18,steps=110)
    ub=2**.5/3*n*(n-1)*(2*n-1)
    print(f'D_{n} exploratory ququart best {z[0]:.6f} classical Cauchy upper {ub:.6f}; diff {z[0]-ub:+.6f} time {time.monotonic()-start:.1f}s',flush=True)
