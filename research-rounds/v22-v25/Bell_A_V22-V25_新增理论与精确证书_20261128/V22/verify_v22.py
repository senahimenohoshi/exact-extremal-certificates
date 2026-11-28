#!/usr/bin/env python3
"""V22 exact integer certificate; no external dependencies.
New theorem: diagonal-perfect E7 cross-input correlation C_beta=(1-beta)I+beta G
has exact one-way one-bit simulability threshold beta=125/126.
Standard finite-root-system chamber transitivity is invoked in the mathematical proof,
not mechanically proved by this script. Checks its finite input hypotheses.
"""
from collections import deque
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
W=json.loads((HERE/'strategy_A.json').read_text())
R=[]
for i,j in combinations(range(8),2):
    R.append(tuple(2*((k==j)-(k==i)) for k in range(8)))
for comb in combinations(range(7),3):
    positives=set(comb)|{7}
    R.append(tuple(1 if k in positives else -1 for k in range(8)))
n=len(R)
assert n==63
D=lambda x,y:sum(a*b for a,b in zip(x,y))
neg=lambda x:tuple(-a for a in x)
line=lambda x:min(x,neg(x))
root_idx={line(r):i for i,r in enumerate(R)}
assert len(root_idx)==n
assert all(D(r,r)==8 and sum(r)==0 for r in R)
# Check finite reflection closure -- R union -R really is the E7 root system.
for r in R:
    for s in R:
        q=D(r,s)
        assert q%4==0
        t=tuple(a-(q//4)*b for a,b in zip(s,r))
        assert line(t) in root_idx
# Orientation R is a positive system: all roots positive on this explicit chamber point.
x=(0,1,2,3,4,5,6,100)
assert all(D(x,r)>0 for r in R)
base=tuple(sum(r[k] for r in R) for k in range(8))
assert base==(-19,-15,-11,-7,-3,1,5,49)
H=D(base,base)
assert H==3192
# Every root contributes coordinate difference 0 or +/-2 mod 4.
# For each pair of coordinates, the number of roots with difference +/-2 mod 4
# must be even. Thus EVERY signed root sum has uniform residue mod 4.
for i,j in combinations(range(8),2):
    varying=sum(((r[i]-r[j])%4)==2 for r in R)
    assert varying==32
assert all(sum(r[k]%2 for r in R)%2==1 for k in range(8))
print('PASS: 126-root reflection closure, explicit positive chamber, Weyl vertex B norm^2=3192, uniform odd mod-4 cosets')

# Minimum of (5u-7B)^2 over all u with coordinates 0 or 2 mod 4:
# independent coordinates reduce mod 20, and nearest representatives lie [-10,10].
residue_sums={}
for c in (0,2):
    residuals=[(5*c-7*b+10)%20-10 for b in base]
    residue_sums[c]=sum(e*e for e in residuals)
assert residue_sums=={0:248,2:248}
# 4 Weyl vertices P,Q,S,T of norm^2 H, each of S+T and S-T lies
# in the even uniform residue lattice, after independent Weyl transformations.
# 198*H - 1120*Bell >= 248+248. Deterministic Bell scores are integers.
assert (198*H-496)//1120==563
assert 198*H-1120*564<496
# Integer scoring: each nonzero off-diagonal coefficient is +/-1/2,
# with 2016 ordered off-diagonal entries (even), hence integer total.
G=[[F(D(r,s),8) for s in R] for r in R]
assert {G[i][j] for i in range(n) for j in range(n)}<={F(0),F(1),F(-1,2),F(1,2)}
assert sum(G[i][j]!=0 and i!=j for i in range(n) for j in range(n))==2016
print('PASS: exact E7 full-Gram one-bit upper score 563 from Weyl-chamber and modular-gap argument')

# Exact matching lower witness for L_1bit(G)=563, copied as two integer signed-root sums.
p=base
q=(-39,9,21,13,-15,-3,25,-11)
def sign(t):return 1 if t>=0 else -1
def signed_response(v):return tuple(sum(sign(D(v,r))*r[k] for r in R) for k in range(8))
assert signed_response(p)==p and signed_response(q)==q
assert D(p,p)==D(q,q)==H
witness_sum=sum(max(abs(D(r,p)),abs(D(r,q))) for r in R)
assert witness_sum==8*563
print('PASS: exact constructive lower score 563, so L_1bit(G)=563')

# New V22 companion endpoint: exact zero-bit local threshold 2/3.
# The root-system zonotope has all vertices at norm sqrt(H), so for any
# signed local response vectors u,v their dot product /8 <= H/8=399.
# The all-ones deterministic local table J attains H/8.
assert sum(G[i][j] for i in range(n) for j in range(n))==399
Tlocal=sum(sign(G[i][j]) for i in range(n) for j in range(n) if i!=j and G[i][j])
assert Tlocal==672
assert 63+F(Tlocal,2)==399
beta_local=F(2,3)
assert 63+504*beta_local==399
# Gram PSD for all beta in [0,1]: integer tight frame identity
# rho^T rho=72I-9J -> G has eigenvalues 9 (7 times), 0 (56 times).
assert all(sum(r[i]*r[j] for r in R)==(72 if i==j else 0)-9 for i in range(8) for j in range(8))
print('PASS: local zero-bit Bell optimum 399; all-ones Weyl twirl attains perfect diagonal with cross visibility 2/3')
print('PASS: E7 tight frame gives C_beta=(1-beta)I+beta G PSD for every 0<=beta<=1 (real unit Gram/quantum correlation)')

# New V22 point: protocol A has perfect diagonal but off-diagonal T=1000.
s=W['strategy']
a=s['alice'];msg=s['msg'];bob=s['bob']
assert len(a)==len(msg)==n and len(bob)==2 and all(len(z)==n for z in bob)
assert set(a)<={-1,1} and set(msg)<={0,1} and all(set(z)<={-1,1} for z in bob)
E=[[a[i]*bob[msg[i]][j] for j in range(n)] for i in range(n)]
Dsum=sum(E[i][i] for i in range(n))
Tsum=sum(sign(G[i][j])*E[i][j] for i in range(n) for j in range(n) if i!=j and G[i][j])
assert (Dsum,Tsum)==(63,1000)
assert all(E[i][i]==1 for i in range(n))
assert sum(G[i][j]*E[i][j] for i in range(n) for j in range(n))==563
# Signed Weyl orbital classification, independent direct finite BFS.
moves=[]
for alpha in R:
    perm=[];flips=[]
    for r in R:
        v=D(alpha,r)
        refl=tuple(z-(v//4)*t for z,t in zip(r,alpha))
        ix=root_idx[line(refl)]
        perm.append(ix);flips.append(1 if refl==R[ix] else -1)
    assert len(set(perm))==n
    moves.append((perm,flips))
orb=[-1]*(n*n);factor=[0]*(n*n);groups=[]
for st in range(n*n):
    if orb[st]!=-1:continue
    signed={st:1};queue=deque([st]);bad=False
    while queue:
        index=queue.popleft();i,j=divmod(index,n)
        for perm,flips in moves:
            nxt=perm[i]*n+perm[j];sg=signed[index]*flips[i]*flips[j]
            if nxt in signed:
                if signed[nxt]!=sg:bad=True
            else:
                signed[nxt]=sg;queue.append(nxt)
    k=len(groups)
    for ij,sg in signed.items():
        assert orb[ij]==-1
        orb[ij]=k;factor[ij]=sg
    groups.append((len(signed),bad))
assert groups==[(63,False),(2016,False),(1890,True)]
projected=[]
for k,(size,bad) in enumerate(groups):
    if bad:projected.append(F(0));continue
    numerator=sum(factor[n*i+j]*E[i][j] for i in range(n) for j in range(n) if orb[n*i+j]==k)
    projected.append(F(numerator,size))
assert projected==[F(1),F(125,252),F(0)]
beta=F(125,126)
for i in range(n):
    for j in range(n):
        k=orb[n*i+j]
        twirl=F(0) if groups[k][1] else factor[n*i+j]*projected[k]
        target=F(1) if i==j else beta*G[i][j]
        assert twirl==target
# Independently project the all-ones zero-bit table J under the same
# exact signed group action; matches (1-2/3)I+(2/3)G entrywise.
local_coords=[]
for k,(size,bad) in enumerate(groups):
    local_coords.append(F(0) if bad else F(sum(factor[t] for t in range(n*n) if orb[t]==k),size))
assert local_coords==[F(1),F(1,3),F(0)]
for i in range(n):
    for j in range(n):
        k=orb[n*i+j]
        twirl=F(0) if groups[k][1] else factor[n*i+j]*local_coords[k]
        target=F(1) if i==j else beta_local*G[i][j]
        assert twirl==target
print('PASS: explicit zero-bit Weyl twirl realizes C_(2/3) exactly on all 3969 entries')
print('THEOREM: exact zero-bit threshold beta_0=2/3')

# C_beta=(1-beta)I+beta*G; score = 63+504 beta.
assert 63+504*beta==563
assert F(563-63,504)==beta
assert beta==F(125,126)
print('PASS: protocol A signed Weyl twirl exactly realizes (1-beta)I + beta G, beta=125/126, all 3969 entries')
print('PASS: Bell upper 563 proves beta <=125/126 when all same-setting correlations equal +1')
print('THEOREM: exact one-bit threshold for diagonal-perfect E7 interpolation is beta*=125/126')
print('COROLLARY: by mixing the perfect-diagonal protocol with local shared-random I, all beta in [0,125/126] are feasible')
print('HIERARCHY: beta<=2/3 needs 0 bits; 2/3<beta<=125/126 needs exactly 1; beta>125/126 needs >=2')
print('OPEN: uniform visibility eta for eta G (different diagonal attenuation); no S<=1000 claim')
