#!/usr/bin/env python3
"""Independent numerical checks (not a proof) for V53 and V56."""
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import norm, qmc

I2=np.eye(2,dtype=complex)
sx=np.array([[0,1],[1,0]],complex)
sy=np.array([[0,-1j],[1j,0]],complex)
sz=np.diag([1,-1]).astype(complex)
G5=np.array([np.kron(sx,I2),np.kron(sy,I2),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)])
I4=np.eye(4,dtype=complex)
B1=1j*G5[0]@G5[1]
B2=1j*G5[2]@G5[3]
Basis=np.array([I4,G5[0],G5[2],G5[4],B1,B2])
rng=np.random.default_rng(3517)
Z,W=roots_legendre(140)
W*=0.75*(1-Z*Z)
C4=5.04703927537

def eval_v53(s):
    b,p,h,r,a,c=map(float,s)
    q=float(np.dot(s,s)); t=np.linalg.norm([p,h,r]); alpha=1+q
    R7=(b*r+a*c)**2+(b*a+c*r)**2+(b*c+a*r)**2+b*b*(p*p+h*h)+a*a*h*h+c*c*p*p
    M2=4*R7
    trBB=20*b*b+12*(a*a+c*c)
    if t>1e-9:
        Bpar=4*(b*b+(c*c*p*p+a*a*h*h+(a*a+c*c)*r*r)/t**2)
        Ae=4*(b*b*t*t+c*c*p*p+a*a*h*h+(a*a+c*c)*r*r+3*a*b*c*r)/t
        trans=(trBB-Bpar)/4
        RZ=M2-2*Ae*Z+Bpar*Z*Z+trans*(1-Z*Z)
    else:
        RZ=np.full_like(Z,M2+trBB/5)
    den=alpha-2*t*Z
    if np.min(den)<=1e-12:
        raise ValueError('QMC quadrature point near singularity')
    U53=float(np.dot(W,np.sqrt(den)-RZ/(2*C4*den**1.5)))
    S=M2+4*b*b+12*(a*a+c*c)/5
    U52=float(np.dot(W,np.sqrt(den))-S/(2*C4*(alpha+2*t)**1.5))
    return U53,U52

for i in range(150):
    x=rng.normal(size=6)*rng.uniform(0.05,0.9)
    X=sum(x[j]*Basis[j] for j in range(6))
    q=float((np.trace(X@X)/4).real)
    assert abs(q-np.dot(x,x))<1e-10
    M=X@X-q*I4
    N=[G5[j]@X+X@G5[j]-2*(x[1] if j==0 else x[2] if j==2 else x[3] if j==4 else 0)*I4 for j in range(5)]
    s_design=np.mean([np.trace((M-e*N[j])@(M-e*N[j])).real/4 for j in range(5) for e in (-1,1)])
    S=np.trace(M@M).real/4+4*x[0]**2+12*(x[4]**2+x[5]**2)/5
    assert abs(s_design-S)<2e-10
    u53,u52=eval_v53(x)
    assert u53<=u52+2e-9,(i,u53,u52)
    if i%30==0:
        print('V53 sample',i,'U53=',round(u53,9),'U52=',round(u52,9),'improvement=',round(u52-u53,9))
print('V53: 150 independent 4x4 matrix/sphere-design checks passed; sharpened envelope <= V52')

# Clifford recursion for k=7,9 from k=5.
def extend(G):
    n=G[0].shape[0]
    return np.array([np.kron(g,sz) for g in G]+[np.kron(np.eye(n),sx),np.kron(np.eye(n),sy)])
G=G5
for k in (5,7,9):
    if len(G)<k:G=extend(G)
    d=G[0].shape[0]
    for trial in range(12):
        b=rng.normal()*0.4
        v=rng.normal(size=k)*0.2
        o=np.zeros((k,k))
        for j in range(k):
            for l in range(j+1,k):o[j,l]=rng.normal()*0.08
        Bs=sum(o[j,l]*(1j*G[j]@G[l]) for j in range(k) for l in range(j+1,k))
        X=b*np.eye(d)+sum(v[j]*G[j] for j in range(k))+Bs
        q=(np.trace(X@X)/d).real
        assert abs(q-(b*b+v@v+np.sum(o**2)))<2e-10
        M=X@X-q*np.eye(d)
        N=[G[j]@X+X@G[j]-2*v[j]*np.eye(d) for j in range(k)]
        exact=np.mean([np.trace((M-e*N[j])@(M-e*N[j])).real/d for j in range(k) for e in (-1,1)])
        form=(np.trace(M@M)/d).real+4*b*b+4*(k-2)/k*np.sum(o**2)
        assert abs(exact-form)<1e-9,(k,trial,exact,form)
    print('V56: Clifford k=',k,' d=',d,' 12 independent 2-design and Casimir tests passed')
print('ALL INDEPENDENT NUMERICAL TESTS PASSED')
