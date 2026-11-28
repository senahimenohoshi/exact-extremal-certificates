#!/usr/bin/env python3
"""Check global Majorana-bilinear Spin(n) trace identity, n=6,8,10.
This is a reproducibility check; Motzkin--Straus is the strict proof.
"""
import numpy as np
rng=np.random.default_rng(12971)
I=np.eye(2, dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
def kronall(arr):
    z=np.array([[1]],complex)
    for a in arr:z=np.kron(z,a)
    return z
def generators(n):
    m=n//2
    gen=[]
    for j in range(m):
        gen.append(kronall([Z]*j+[X]+[I]*(m-j-1)))
        gen.append(kronall([Z]*j+[Y]+[I]*(m-j-1)))
    return gen

def random_plane(n):
    a=rng.normal(size=n);a/=np.linalg.norm(a)
    b=rng.normal(size=n);b-=a*np.dot(a,b);b/=np.linalg.norm(b)
    return a,b
for n in (6,8,10):
    G=generators(n)
    d=G[0].shape[0]
    for a in G:
        assert np.max(np.abs(a@a-np.eye(d)))<1e-12
    maxerr=0
    for _ in range(40):
        u,v=random_plane(n);x,y=random_plane(n)
        U=sum(z*g for z,g in zip(u,G));V=sum(z*g for z,g in zip(v,G));
        Xh=sum(z*g for z,g in zip(x,G));Yh=sum(z*g for z,g in zip(y,G));
        A=1j*U@V;B=1j*Xh@Yh
        Aa=np.outer(u,v)-np.outer(v,u);Bb=np.outer(x,y)-np.outer(y,x)
        Pa=np.outer(u,u)+np.outer(v,v);Pb=np.outer(x,x)+np.outer(y,y)
        det=float(np.dot(u,x)*np.dot(v,y)-np.dot(u,y)*np.dot(v,x))
        q=complex(np.trace(A@B@A@B)/d)
        qgeom=1-2*np.trace(Pa@Pb)+4*det*det
        maxerr=max(maxerr,abs(q-qgeom),np.max(np.abs(A@A-np.eye(d))))
    star=[1j*G[j]@G[n-1] for j in range(n-1)]
    qstar=np.mean([np.trace(a@b@a@b).real/d for a in star for b in star])
    sharp=-(n-3)/(n-1)
    assert abs(qstar-sharp)<1e-12 and maxerr<1e-10
    print(f'[MAJORANA] n={n}, spinor_dim={d}, max_pair_error={maxerr:.3g}, sharp_Q={qstar:.12f}')

# Sharp Jensen coefficient as a controlled small-variance perturbation.
G=generators(4)
# Different basis: for original ququart five Clifford gamma operators
G=np.array([np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y),np.kron(Z,Z)])
A=G[0]
for theta in (0.1,0.01,0.001):
    B=np.cos(theta)*G[1]+np.sin(theta)*(1j*G[1]@G[2])
    assert np.max(abs(B@B-np.eye(4)))<1e-10
    c=np.trace(A@B).real/4
    assert abs(c)<1e-12
    anti=(A@B+B@A)/2
    v=np.trace(anti@anti).real/4
    K=(np.sum(abs(np.linalg.eigvalsh(A+B)))+np.sum(abs(np.linalg.eigvalsh(A-B))))/8
    g=(np.sqrt(1+c)+np.sqrt(1-c))/np.sqrt(2)
    ratio=(g-K)/v
    print(f'[JENSEN SHARPNESS] theta={theta:g}, variance={v:.3g}, ratio={ratio:.12f}, limit={1/(4*np.sqrt(2)):.12f}')
    assert ratio>=1/(4*np.sqrt(2))-1e-8
print('GENERAL MAJORANA CHECKS PASSED')
