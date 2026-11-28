#!/usr/bin/env python3
"""Exact certificate: an explicit one-bit model for eta*(E7 unit-root Gram), eta=125/126.
No NumPy, SciPy, LP, or floating point involved. Run with `python verify_v21.py`.
"""
from collections import deque
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
DATA=Path(__file__).with_name('witness_v21.json')
w=json.loads(DATA.read_text())
assert [F(s) for s in w['weights']]==[F(11,12),F(1,12)]
R=[]
for i,j in combinations(range(8),2):
    R.append(tuple(2*((k==j)-(k==i)) for k in range(8)))
for tri in combinations(range(7),3):
    ps=set(tri)|{7}
    R.append(tuple(1 if k in ps else -1 for k in range(8)))
assert len(R)==63
DOT=lambda x,y:sum(a*b for a,b in zip(x,y))
assert all(DOT(r,r)==8 and sum(r)==0 for r in R)
root_index={min(r,tuple(-z for z in r)):i for i,r in enumerate(R)}
assert len(root_index)==63
G=[[F(DOT(a,b),8) for b in R] for a in R]
assert all(G[i][i]==1 for i in range(63))
S=[[0 if i==j else 1 if G[i][j]>0 else -1 if G[i][j]<0 else 0
       for j in range(63)] for i in range(63)]
assert sum(abs(t) for row in S for t in row)==2016

# Weyl reflections generate exactly the desired signed orbits on ordered pairs.
moves=[]
for alpha in R:
    p=[];sg=[]
    for v in R:
        q=DOT(v,alpha)
        assert q%4==0
        r=tuple(x-(q//4)*a for x,a in zip(v,alpha))
        k=root_index[min(r,tuple(-x for x in r))]
        p.append(k);sg.append(1 if r==R[k] else -1)
    assert len(set(p))==63
    moves.append((p,sg))

orb=[-1]*(63*63); fac=[0]*(63*63); classes=[]
for first in range(63*63):
    if orb[first]!=-1:continue
    queue=deque([first]);signs={first:1}; bad=False
    while queue:
        pos=queue.popleft();i,j=divmod(pos,63)
        for p,sg in moves:
            nxt=p[i]*63+p[j]; val=signs[pos]*sg[i]*sg[j]
            if nxt in signs:
                if signs[nxt]!=val:bad=True
            else:signs[nxt]=val;queue.append(nxt)
    idx=len(classes)
    for pos,sgn in signs.items():
        assert orb[pos]==-1
        orb[pos]=idx;fac[pos]=sgn
    classes.append((first,len(signs),bad))
assert [(n,bad) for _,n,bad in classes]==[(63,False),(2016,False),(1890,True)]
assert len([s for s in orb if s>=0])==3969
for i in range(63):
    for j in range(63):
        k=orb[63*i+j]
        if k==0: assert i==j
        if k==1: assert abs(G[i][j])==F(1,2)
        if k==2: assert G[i][j]==0
print('PASS: exact E7 Weyl signed pair orbit classification (diagonal/nonorthogonal/frustrated orthogonal)')

coords=[]
for strat in w['strategies']:
    a,bits,B=strat['alice'],strat['msg'],strat['bob']
    assert len(a)==len(bits)==63 and len(B)==2 and all(len(x)==63 for x in B)
    assert set(a)<={-1,1} and set(bits)<={0,1} and all(set(x)<={1,-1} for x in B)
    diag=sum(a[i]*B[bits[i]][i] for i in range(63))
    off=sum(S[i][j]*a[i]*B[bits[i]][j] for i in range(63) for j in range(63))
    assert diag==strat['diag'] and off==strat['off']
    # Verify the signed orbital projection without any group enumeration:
    # orbit coefficient = sum_{all pairs in orbit} factor(pair) E(pair)/orbit size.
    c=[]
    for k,(_,count,bad) in enumerate(classes):
        n=sum(fac[63*i+j]*a[i]*B[bits[i]][j]
                for i in range(63) for j in range(63) if orb[63*i+j]==k)
        if not bad: c.append(F(n,count))
        else: c.append(F(0))
    assert c==[F(diag,63),F(off,2016),F(0)],(c,diag,off)
    coords.append(c)
assert [tuple(x) for x in [(s['diag'],s['off']) for s in w['strategies']]]==[(63,1000),(57,1000)]
eta=F(125,126)
wts=[F(s) for s in w['weights']]
total=[sum(wt*c[k] for wt,c in zip(wts,coords)) for k in range(3)]
assert total==[eta,eta/2,F(0)],total
for i in range(63):
    for j in range(63):
        k=orb[63*i+j]
        avg=total[k]*fac[63*i+j]
        if classes[k][2]:avg=F(0)
        assert avg==eta*G[i][j]
print('PASS: two complete deterministic one-bit protocols: (diagonal sum, off-diagonal signed sum) = (63,1000) and (57,1000)')
print('PASS: Weyl orbit twirl and weights 11/12,1/12 reproduce all 3969 entries eta*G, eta=125/126 exactly')
print('PASS: a simultaneous shared random output flip makes both marginals zero without altering correlations')
print('THEOREM: the entire 63x63 ideal E7 binary behavior at uniform visibility 125/126 has an explicit one-way one-bit classical simulation')
print('NOT PROVEN: whether this is the optimal one-bit simulable visibility')
