#!/usr/bin/env python3
"""Optional NumPy physical realization check; existence proof uses verify_v11.py (stdlib)."""
import json
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
I=np.eye(2, dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.array([[1,0],[0,-1]],complex)
G=[]
for j in range(3):
 for P in (X,Y):
  g=[Z]*j+[P]+[I]*(2-j)
  gamma=np.kron(np.kron(g[0],g[1]),g[2])
  G.append(gamma)
G=np.array(G)
for i in range(6):
 for j in range(6):
  anti=G[i]@G[j]+G[j]@G[i]
  assert np.max(np.abs(anti-(2*np.eye(8) if i==j else 0)))<1e-12

def quantum_value(rows):
    B=np.array(rows,dtype=float)
    n=len(B); ii,jj=np.triu_indices(n,1)
    bp=B[ii]+B[jj];bm=B[ii]-B[jj]
    npnorm=np.linalg.norm(bp,axis=1); nmnorm=np.linalg.norm(bm,axis=1)
    P=bp/np.maximum(npnorm,1e-100)[:,None]
    M=bm/np.maximum(nmnorm,1e-100)[:,None]
    P[npnorm==0,0]=1;M[nmnorm==0,0]=1
    Aplus=np.einsum('rk,kab->rab',P,G)
    Aminus=np.einsum('rk,kab->rab',M,G)
    if n<=20:
        assert np.max(np.abs(Aplus@Aplus-np.eye(8)))<1e-9
        assert np.max(np.abs(Aminus@Aminus-np.eye(8)))<1e-9
    # Bell score under Phi8, A_x, B_x = A_x^transpose.
    # Gram M=RR^T -> score=sum_i Tr(K_i^2)/8
    K=np.zeros((n,8,8),complex)
    np.add.at(K,ii,(Aplus+Aminus)/np.sqrt(2))
    np.add.at(K,jj,(Aplus-Aminus)/np.sqrt(2))
    score=float(np.einsum('iab,iba->',K,K).real/8)
    S=(npnorm+nmnorm).sum()
    H=float((B*B).sum())
    rank6lb=float(S*S/(2*H))
    assert score+1e-8>=rank6lb
    return score,rank6lb

if __name__=='__main__':
 for n in (20,38,39,40):
    rows=json.loads((ROOT/f'optimized_D{n}_k6.json').read_text())['rows']
    score,lb=quantum_value(rows)
    print(f'D_{n}: explicitly realized local d=8 score={score:.9f}, exact-dual vector lower bound={lb:.9f}, PASS')
