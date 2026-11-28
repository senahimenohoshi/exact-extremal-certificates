#!/usr/bin/env python3
"""Independent reproducible checks of Bell A V96-V98.

V96/V97 mathematical proofs are in markdown; this script checks representation
identities, finite exact witnesses, random complex mixed 2-fermion states,
and the trace-norm Jensen deficit for random ququart involutions.
"""
from fractions import Fraction as F
from itertools import combinations
import numpy as np

rng = np.random.default_rng(20261129)


def graph_form(n, w):
    ed=list(combinations(range(n),2))
    assert len(ed)==len(w)
    deg=[sum(w[t] for t,(i,j) in enumerate(ed) if k in (i,j)) for k in range(n)]
    diagpur=sum(x*x for x in w)
    adj=sum(w[i]*w[j] for i in range(len(ed)) for j in range(len(ed))
            if i!=j and set(ed[i]).intersection(ed[j]))
    residual=sum(x*x for x in deg)-2*diagpur-adj
    assert (residual==0) if all(isinstance(x,F) for x in w) else abs(residual)<1e-10
    return adj

# Exact star saturation and small-graph examples
for n in (4,5,6,9,12):
    edges=list(combinations(range(n),2))
    w=[F(1,n-1) if n-1 in e else F(0) for e in edges]
    v=graph_form(n,w)
    assert v == F(n-2,n-1)
    print(f"[EXACT STAR] n={n} purity-gap={v}, sharp={F(n-2,n-1)}")

# n=4 triangular extremal also matches 2/3
edges=list(combinations(range(4),2))
w=[F(1,3) if set(e)<=set((0,1,2)) else F(0) for e in edges]
assert graph_form(4,w)==F(2,3)
print('[EXACT TRIANGLE] n=4 = 2/3')


def antitensors(n):
    ed=list(combinations(range(n),2))
    T=np.zeros((len(ed),n,n),dtype=complex)
    for s,(i,j) in enumerate(ed):
        T[s,i,j]=2**(-.5)
        T[s,j,i]=-2**(-.5)
    return ed,T

def one_body(rho,T):
    # If Psi = sum_e c_e (ei wedge ej), one-body gamma = 2 (T(Psi) T(Psi)^dagger)
    return 2*np.einsum('ab,aij,bkj->ik',rho,T,T.conj(),optimize=True)

def wedge_rep(U,ed):
    W=np.empty((len(ed),len(ed)),complex)
    for i,(a,b) in enumerate(ed):
        for j,(c,d) in enumerate(ed):
            W[i,j]=U[a,c]*U[b,d]-U[a,d]*U[b,c]
    return W

for n in (4,5,6,8):
    ed,T=antitensors(n)
    D=len(ed)
    maxerr=0.0
    smallestgap=1e100
    for repeat in range(30):
        z=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D))
        rho=z@z.conj().T
        rho/=np.trace(rho).real
        g=one_body(rho,T)
        vals,U=np.linalg.eigh(g)
        W=wedge_rep(U,ed)
        rhop=W.conj().T@rho@W
        gp=one_body(rhop,T)
        w=np.diag(rhop).real
        M=np.array([sum(w[i] for i,e in enumerate(ed) if k in e) for k in range(n)])
        maxerr=max(maxerr,np.linalg.norm(gp-np.diag(M)),np.linalg.norm(W.conj().T@W-np.eye(D)))
        trrho2=np.trace(rho@rho).real
        trgamma2=np.trace(g@g).real
        graph=graph_form(n,w)
        off=np.sum(abs(rhop)**2)-np.sum(w*w)
        maxerr=max(maxerr,abs(trgamma2-2*trrho2-(graph-2*off)))
        smallestgap=min(smallestgap,(n-2)/(n-1) -(trgamma2-2*trrho2))
    print(f'[MIXED 2-FERMION] n={n}, max identity err={maxerr:.2e}, min inequality gap={smallestgap:.6f}')
    assert maxerr<1e-10 and smallestgap>-1e-10

sx=np.array([[0,1],[1,0]],complex)
sy=np.array([[0,-1j],[1j,0]],complex)
sz=np.diag([1,-1]).astype(complex)
I2=np.eye(2,dtype=complex)
G=np.array([np.kron(sx,I2),np.kron(sy,I2),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)])
T=[];edges=[]
for i in range(5):
    for j in range(i+1,5):
        T.append(1j*G[i]@G[j]);edges.append((i,j))
for i in range(5):
    T.append(G[i]);edges.append((i,5))
T=np.array(T)
assert np.max(np.abs(np.einsum('aij,bji->ab',T,T)/4-np.eye(15)))<1e-12

def invol():
    z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    U,_=np.linalg.qr(z)
    return U@np.diag([1,1,-1,-1])@U.conj().T

def form(A):
    co=np.einsum('aij,ji->a',T,A).real/4
    s=np.zeros((6,6))
    for v,(i,j) in zip(co,edges):s[i,j]=v;s[j,i]=-v
    return co,s

max_err=0
min_defect=1e100
for i in range(700):
    A,B=invol(),invol()
    a,aa=form(A);b,bb=form(B)
    Pa=aa@aa.T;Pb=bb@bb.T
    c=np.trace(A@B).real/4
    qt=np.trace(A@B@A@B).real/4
    qgeom=1-2*np.trace(Pa@Pb).real+4*(a@b)**2
    Z=(A@B+B@A)/2-c*np.eye(4)
    v=(np.trace(Z@Z).real/4)
    nuclear=(np.linalg.eigvalsh(A+B).__abs__().sum()+np.abs(np.linalg.eigvalsh(A-B)).sum())/8
    g=(np.sqrt(1+c)+np.sqrt(1-c))/np.sqrt(2)
    pieces=[abs(qgeom-qt),abs(c-a@b),np.max(abs(Pa@Pa-Pa)),abs(v-((1+qt)/2-c*c))]
    max_err=max(max_err,*pieces)
    min_defect=min(min_defect, g-nuclear-v/(4*np.sqrt(2)))
print(f'[QUQUART] 700 random pairs, max spin6 err={max_err:.2e}, min Jensen margin={min_defect:.3e}')
assert max_err<2e-10 and min_defect>-1e-12

# Exact Clifford 5 ensemble: Q=-3/5, normalized commutator squared=16/5
Q=0.;COMM=0.;C2=0.;V=0.
for A in G:
    for B in G:
        q=np.trace(A@B@A@B).real/4
        c=np.trace(A@B).real/4
        v=(1+q)/2-c*c
        comm=A@B-B@A
        Q+=q/25
        COMM+=np.linalg.norm(comm,'fro')**2/25
        C2+=c*c/25
        V+=v/25
assert abs(Q+3/5)<1e-12 and abs(COMM-64/5)<1e-12
assert abs(C2-1/5)<1e-12 and abs(V)<1e-12
print(f'[SHARP] Q={Q:.12f}, comm2={COMM:.12f}, c2+v={C2+V:.12f}')
print('ALL CHECKS PASSED')
