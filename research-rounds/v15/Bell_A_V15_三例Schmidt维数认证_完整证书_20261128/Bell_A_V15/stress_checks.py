"""Numerical sanity checks only, NOT a mathematical proof."""
import numpy as np
from math import sqrt
rng=np.random.default_rng(20261128)
n=15;k=5;mu=2/n;m=n*(n-1)//2
for it in range(1000):
    B=rng.standard_normal((n,k))
    if it%3==1: B*=rng.uniform(.01,3,(n,1))
    if it%7==0: B[rng.integers(0,n)]=0
    H=np.sum(B*B);p=np.sum(B*B,axis=1)/H; b=B/np.sqrt(H)
    v=np.sum((p-1/n)**2);p2=np.sum(p*p)
    A=mu+sqrt(2*(n-2)*v/n)
    BB=mu+(n-4)/(n-2)*sqrt((n-1)*v/n)
    J=(n-2)*v/(sqrt(mu)*(sqrt(BB)+sqrt(mu))**2)
    S=b.T@b;z=np.sum(S*S)
    t=(z-p2)/2
    ii,jj=np.triu_indices(n,1)
    objective=(np.linalg.norm(b[ii]+b[jj],axis=1)+np.linalg.norm(b[ii]-b[jj],axis=1)).sum()
    if t>1e-10:
        lam=.2+sqrt(.8*max(0,z-.2));C=lam*p2-p2*p2
        X=max(t/A**1.5, t**2.5/C**1.5)
        est=(n-1)*sqrt(2*n)-J-X-1.25*X**2/(m*sqrt(mu))
    else:est=(n-1)*sqrt(2*n)-J
    assert objective<est+1e-8,(it,objective,est,v,z)
print('PASS: 1000 randomized angular/length stress checks; not an optimality proof')
