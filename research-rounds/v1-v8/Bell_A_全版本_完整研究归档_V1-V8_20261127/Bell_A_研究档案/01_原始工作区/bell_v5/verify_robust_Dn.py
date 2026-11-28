#!/usr/bin/env python3
"""Numerical consistency checks only (not a formal proof) for the V5 robust D_n theorem."""
import numpy as np

def root_frame(n):
  R=[]
  for i in range(n):
   for j in range(i+1,n):
    for s in [+1,-1]:
     v=np.zeros(n);v[i]=s/2**.5;v[j]=1/2**.5;R.append(v)
  return np.array(R)

def test(seed=32):
  rng=np.random.default_rng(seed)
  for n in [4,5,8,12]:
   R=root_frame(n);m=len(R);lam=n-1;M=R@R.T;P=M/lam
   assert np.allclose(R.T@R,lam*np.eye(n),atol=1e-10)
   for noise in [0,0.001,0.03,0.2,1.0]:
    U=R+noise*rng.normal(size=R.shape)
    V=R+noise*rng.normal(size=R.shape)
    U/=np.linalg.norm(U,axis=1,keepdims=True)
    V/=np.linalg.norm(V,axis=1,keepdims=True)
    epsilon=lam*m-np.trace(U.T@M@V)
    assert epsilon>-1e-9
    epsilon=max(0.0,epsilon)
    r=(2*epsilon/lam)**0.5
    right=(2*lam+lam**.5+2*m**.5)*r+(lam+lam**.5+1)*r*r
    observed=np.linalg.norm(U@V.T-M,'fro')
    assert observed<=right+1e-8,(n,noise,observed,right)
    E=(np.eye(m)-P)@U;F=(np.eye(m)-P)@V
    rhs=lam/2*(np.linalg.norm(E)**2+np.linalg.norm(F)**2+np.linalg.norm(P@(U-V))**2)
    assert abs(rhs-epsilon)<1e-7,(n,noise,epsilon,rhs)
  print('PASS: robust correlation bound and spectral square identity numerically checked, n=4,5,8,12')

if __name__=='__main__':test()
