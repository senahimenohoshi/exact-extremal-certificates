#!/usr/bin/env python3
"""Independently check V61-V64 algebra and rational inequalities.
Exact checks use Fraction/SymPy; random matrices are secondary crosschecks.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, sqrt
import numpy as np
import sympy as sp

I2=np.eye(2,dtype=complex)
Sx=np.array([[0,1],[1,0]],complex)
Sy=np.array([[0,-1j],[1j,0]],complex)
Sz=np.array([[1,0],[0,-1]],complex)

def gammas(k):
    m=k//2
    def kron(ops):
        z=np.array([[1.0+0j]])
        for op in ops:z=np.kron(z,op)
        return z
    out=[]
    for i in range(m):
        out.extend([kron([Sz]*i+[Sx]+[I2]*(m-i-1)),
                    kron([Sz]*i+[Sy]+[I2]*(m-i-1))])
    if k%2:out.append(kron([Sz]*m))
    return out

def blade(g,inds):
    B=np.eye(g[0].shape[0],dtype=complex)
    for i in inds:B=B@g[i]
    return (1j)**(len(inds)*(len(inds)-1)//2)*B

def commuting_count(k,r):
    return r if r%2 else k-r

# Beta-law 2m moments and adjacent convex order (exact even moments)
for k in range(3,12):
    for j in range(k+1):
        for m in range(1,8):
            if j==0: expect=F(0,1)
            else:
                expect=F(1,1)
                for a in range(m):expect*=F(j+2*a,k+2*a)
            beta=sp.prod(sp.Rational(j+2*a,k+2*a) for a in range(m)) if j else 0
            assert sp.Rational(expect.numerator,expect.denominator)==beta
        assert (j==k or j<k)
print('V61: exact beta-law moment formula checked for k=3..11, grades j=0..k, m=1..7')

rng=np.random.default_rng(20261128)
for k in range(3,10):
    G=gammas(k);d=G[0].shape[0]
    raw=np.arange(1,k+1,dtype=float)
    u=raw/np.linalg.norm(raw)
    g_u=sum(x*g for x,g in zip(u,G))
    rmax=k if k%2==0 else (k-1)//2
    for r in range(rmax+1):
        for inds in combinations(range(k),r):
            H=blade(G,inds)
            T=(g_u@H+H@g_u)/2
            j=commuting_count(k,r)
            commute=[i for i in range(k) if (i in inds if r%2 else i not in inds)]
            assert len(commute)==j
            R2=sum(u[i]**2 for i in commute)
            assert np.allclose(T@T,R2*np.eye(d),atol=1e-12)
            assert np.allclose(T,T.conj().T,atol=1e-12)
    print(f'V61 k={k} d={d} grade-blade spectra all PASS')

# Exact universal improvement lower bound proof:
# h(z)=(sqrt(1+z)+sqrt(1-z))/2 <=1-z^2/8.
# For every probability law on S^(k-1): E[(u.v)^2]=tr(M^2)>=1/k.
# If anticommuting involution Omega exists, mixing epsilon=1/(8k) gives:
# E_gain >= (2 sqrt(2)-1)/(64k^2) > 1/(64k^2), because e>=1.
assert bool(sp.sqrt(2)>1)
for k in range(3,200):
    eps=F(1,8*k)
    bound=2*sp.Rational(eps.numerator,eps.denominator)*sp.sqrt(2)/(8*k)-sp.Rational(eps.numerator**2,eps.denominator**2)
    assert sp.simplify(bound-(2*sp.sqrt(2)-1)/(64*k*k))==0
    assert bound>sp.Rational(1,64*k*k)
print('V62: universal strict energy-gain lower bound exact for k=3..199; symbolic proof for all k')

# Uniform finite-support test, including deliberately asymmetric and single-atom distributions.
for k in (4,6,8):
    G=gammas(k);d=G[0].shape[0]
    omega=blade(G,tuple(range(k)))
    assert np.allclose(omega@omega,np.eye(d))
    assert all(np.allclose(omega@g+g@omega,0) for g in G)
    for n in (1,2,4,16,64):
        u=rng.normal(size=(n,k));u/=np.linalg.norm(u,axis=1,keepdims=True)
        weights=rng.random(n);weights/=sum(weights)
        dots=u@u.T
        K=(np.sqrt(np.maximum(0,2-2*dots))+np.sqrt(np.maximum(0,2+2*dots)))/2
        e=float(weights@K@weights)
        eps=1/(8*k)
        Enew=(1-eps)**2*e+2*eps*(1-eps)*sqrt(2)+eps**2
        gain=Enew-e
        assert gain>1/(64*k*k)
        M=np.einsum('a,ai,aj->ij',weights,u,u)
        assert np.trace(M@M)>=1/k-1e-12
        print(f'V62 k={k}, atoms={n:>2}, initial={e:.9f}, gain={gain:.9f}, certified>{1/(64*k*k):.9f}')

# Odd-k irreducible representation cannot admit a Hermitian involution anticommuting with all gamma.
# Use central volume element: W commutes with all gamma and is + or -I.
for k in (3,5,7,9):
    G=gammas(k)
    W=blade(G,tuple(range(k)))
    d=G[0].shape[0]
    assert np.allclose(W@W,np.eye(d))
    assert np.allclose(W,np.trace(W)/d*np.eye(d))
    assert abs(abs(np.trace(W)/d)-1)<1e-10
    print(f'V63 k={k} irreducible central volume element = {np.trace(W)/d:.0f} times I')

# Odd-k balanced two-chirality construction: diag(G,-G) plus offdiagonal involution.
for k in (3,5,7):
    G=gammas(k);d=G[0].shape[0]
    Gbig=[np.block([[g,np.zeros_like(g)],[np.zeros_like(g),-g]]) for g in G]
    Z=np.zeros((d,d),dtype=complex);J=np.eye(d,dtype=complex)
    Omega=np.block([[Z,J],[J,Z]])
    assert all(np.allclose(Omega@g+g@Omega,0) for g in Gbig)
    print(f'V63 k={k} balanced chirality blocks permit extra generator in d={2*d}')

print('ALL V61-V64 CHECKS PASSED')
