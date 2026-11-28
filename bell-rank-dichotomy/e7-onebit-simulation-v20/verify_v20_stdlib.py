#!/usr/bin/env python3
"""V20 standalone exact certificate: one-bit classical simulation of all
binary-output E7 Gram correlations after a common root direction is deleted.
Uses Python standard library only. No LP solver, numpy, symbolic libraries.
"""
from itertools import combinations
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
j=json.loads((HERE/'model_exact.json').read_text())
R=[]
for i,k in combinations(range(8),2):
    R.append(tuple(2*((q==k)-(q==i)) for q in range(8)))
for tri in combinations(range(7),3):
    pos=set(tri)|{7}
    R.append(tuple(1 if t in pos else -1 for t in range(8)))
assert len(R)==63

def dot(x,y): return sum(a*b for a,b in zip(x,y))
def line(v): return min(v,tuple(-x for x in v))
assert all(dot(x,x)==8 and sum(x)==0 for x in R)
rep={line(r):k for k,r in enumerate(R)}
assert len(rep)==63
r0=R[0]

def refl(v,a):
    t=dot(v,a)
    assert t%4==0
    return tuple(x-(t//4)*y for x,y in zip(v,a))

# Exact signed Weyl stabilizer of the deleted root direction.
reflections=[a for a in R[1:] if dot(a,r0)==0]
assert len(reflections)==30
moves=[]
for alpha in reflections:
    perm=[];sign=[]
    assert refl(r0,alpha)==r0
    for r in R[1:]:
        v=refl(r,alpha)
        k=rep[line(v)]
        assert 1<=k<=62
        perm.append(k-1)
        sign.append(1 if v==R[k] else -1)
    assert len(set(perm))==62
    moves.append((perm,sign))

N=62*62
orbit=[-1]*N
factor=[0]*N
classes=[];frustrated=[]
for start in range(N):
    if orbit[start]!=-1:continue
    vals={start:1};queue=deque([start]);bad=False
    while queue:
        t=queue.popleft();u,v=divmod(t,62)
        for perm,sg in moves:
            nxt=perm[u]*62+perm[v]
            si=vals[t]*sg[u]*sg[v]
            if nxt in vals:
                if vals[nxt]!=si:bad=True
            else:vals[nxt]=si;queue.append(nxt)
    ix=-2-len(frustrated) if bad else len(classes)
    (frustrated if bad else classes).append((start,len(vals)))
    for pos,si in vals.items():
        assert orbit[pos]==-1
        orbit[pos]=ix;factor[pos]=si
assert all(x!=-1 for x in orbit)
assert [x[1] for x in classes]==[32,480,32,480,480,480,30,480]
assert sorted(x[1] for x in frustrated)==[30,360,480,480]
assert sum(x[1] for x in classes+frustrated)==N
print('PASS: signed Weyl stabilizer, 8 valid orbitals + 4 forced-zero orbitals, 3844 matrix entries')

# Check that E7 Gram correlations are H-invariant, with exact orbital coordinates.
target=[]
for k,(start,sz) in enumerate(classes):
    a,b=divmod(start,62)
    val=F(dot(R[a+1],R[b+1]),8)
    for t,c in enumerate(orbit):
        if c==k:
            u,v=divmod(t,62)
            assert F(dot(R[u+1],R[v+1]),8)==factor[t]*val
    target.append(val)
for k,(_,sz) in enumerate(frustrated):
    for t,c in enumerate(orbit):
        if c==-2-k:
            u,v=divmod(t,62)
            assert dot(R[u+1],R[v+1])==0
assert target==[F(1),F(1,2),F(1,2),F(0),F(-1,2),F(-1,2),F(1),F(1,2)]
print('PASS: quantum Gram table lies in the 8-dimensional invariant subspace')

weights=[F(s) for s in j['weights_exact']]
assert len(weights)==7 and min(weights)>0 and sum(weights)==1
num_orbits=[z[1] for z in classes]
coefs=[F(0) for _ in classes]
for weight,s in zip(weights,j['strategies']):
    a=s['alice'];bit=s['msg'];B=s['bob']
    assert len(a)==len(bit)==62 and len(B)==2 and all(len(b)==62 for b in B)
    assert set(a)<={1,-1} and set(bit)<={0,1} and set(B[0])<={1,-1} and set(B[1])<={1,-1}
    nums=[0]*len(classes)
    for t,k in enumerate(orbit):
        if k>=0:
            i,h=divmod(t,62)
            nums[k]+=factor[t]*a[i]*B[bit[i]][h]
    assert nums==s['nums'],(nums,s['nums'])
    for k,n in enumerate(nums):coefs[k]+=weight*F(n,num_orbits[k])
assert coefs==target,(coefs,target)
print('PASS: seven explicit deterministic one-bit protocols, exact positive rational weights')
print('PROVEN: H-twirl of seven weighted protocols = 62x62 E7 Gram correlation matrix')
print('PROVEN: global shared output flip gives zero marginals, hence the full ideal binary-output joint distribution')
print('COROLLARY: no Bell linear functional on these 62x62 root correlations can separate quantum from one-bit classical communication')
print('COROLLARY: the same holds on ANY common proper subset of the original 63 root measurements')
print('certificate weights:',', '.join(map(str,weights)))
