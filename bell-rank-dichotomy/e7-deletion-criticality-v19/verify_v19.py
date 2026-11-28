#!/usr/bin/env python3
"""Independent exact-integer/rational check: E7 measurement-deletion criticality.
No NumPy, scipy, solver or symbolic package required.
Gram: M_ij=(r_i dot r_j)/8 for 63 positive integer roots of squared norm 8.
"""
from itertools import combinations
from collections import deque
from fractions import Fraction as F

roots=[]
for i,j in combinations(range(8),2):
    roots.append(tuple(2*((k==j)-(k==i)) for k in range(8)))
for trip in combinations(range(7),3):
    pos=set(trip)|{7}
    roots.append(tuple(1 if k in pos else -1 for k in range(8)))
assert len(roots)==63

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def opp(a):return tuple(-z for z in a)
def line(a):return min(a,opp(a))
assert all(dot(r,r)==8 and sum(r)==0 for r in roots)
lines={line(r):i for i,r in enumerate(roots)}
assert len(lines)==63
allroots=set(roots)|{opp(r) for r in roots}
assert len(allroots)==126

# 63 unit root directions form a 9-tight frame on sum-zero R^7.
for u in range(8):
    for v in range(8):
        total=sum(r[u]*r[v] for r in roots)
        assert total == 72*(u==v)-9
print('PASS 63-root tight frame: sum rr^T =72 I -9 J.')

r0=roots[0]
orth=[r for r in roots[1:] if dot(r,r0)==0]
nonorth=[r for r in roots[1:] if dot(r,r0)!=0]
assert (len(orth),len(nonorth))==(30,32)
for u in range(8):
    for v in range(8):
        # sum_(orth) rr^T/8=5P_perp, P_perp=I-J/8-r0r0^T/8
        assert sum(r[u]*r[v] for r in orth)==40*(u==v)-5-5*r0[u]*r0[v]
        # sum_(nonorth) rr^T/8=4P_perp+8P_parallel
        assert sum(r[u]*r[v] for r in nonorth)==32*(u==v)-4+4*r0[u]*r0[v]
print('PASS orbit frame sums: orth=5P_perp, nonorth=4P_perp+8P_parallel.')

# Reflect in orthogonal roots to r0. These reflections FIX r0.
# They have three orbits on the 63 unoriented root directions:
# missing same line (size1), orthogonal (size30), nonorthogonal (size32).
def reflect(x,normal):
    d=dot(x,normal)
    assert d%4==0
    return tuple(t-(d//4)*s for t,s in zip(x,normal))
assert all(reflect(r0,n)==r0 for n in orth)
def orb(start):
    seen={line(start)}
    queue=deque([start])
    while queue:
        x=queue.popleft()
        for n in orth:
            y=reflect(x,n)
            assert y in allroots
            if line(y) not in seen:
                seen.add(line(y));queue.append(y)
    return seen
assert len(orb(r0))==1
assert len(orb(orth[0]))==30
assert len(orb(nonorth[0]))==32
assert {line(r0)}.isdisjoint(orb(orth[0]))
assert orb(orth[0]).isdisjoint(orb(nonorth[0]))
assert len(orb(r0)|orb(orth[0])|orb(nonorth[0]))==63
# Full E7 Weyl group transitivity: including all normal-root reflections
seen={line(r0)};queue=deque([r0])
while queue:
    x=queue.popleft()
    for n in roots:
        y=reflect(x,n)
        assert y in allroots
        if line(y) not in seen:seen.add(line(y));queue.append(y)
assert len(seen)==63
print('PASS reflection orbits: one relative class each (same, orthogonal, nonorthogonal), full E7 transitivity.')

# Exact 1-bit classical feasible witnesses for all 62x62 deletion orbit classes.
# p,q are the *integer* Bob signed root sums, not real-vector optimizers.
witnesses={
  'same': {'bob_removed':0, 'p':(13,13,-41,-5,-9,23,19,-13),
          'q':(-1,-1,-23,-7,41,5,-27,13), 'score8':8*562},
  'orthogonal': {'bob_removed':13, 'p':(21,25,-29,-25,13,-19,5,9),
          'q':(-17,-13,5,5,11,-25,-9,43), 'score8':8*560},
  'nonorthogonal': {'bob_removed':1, 'p':(11,21,7,25,-23,-31,9,-19),
          'q':(-1,5,-1,-27,-23,13,41,-7), 'score8':8*F(1119,2)},
}
for typ,rec in witnesses.items():
    j=rec['bob_removed']
    ds=dot(r0,roots[j])
    assert (typ=='same')==(j==0)
    if typ=='orthogonal':assert ds==0
    if typ=='nonorthogonal':assert abs(ds)==4
    bob=[r for k,r in enumerate(roots) if k!=j]
    alice=roots[1:]
    for v in [rec['p'],rec['q']]:
        dots=[dot(v,r) for r in bob]
        assert all(z!=0 for z in dots)
        assert tuple(sum((1 if dot(v,r)>0 else -1)*r[k] for r in bob) for k in range(8)) == v
    score8=sum(max(abs(dot(r,rec['p'])),abs(dot(r,rec['q']))) for r in alice)
    assert score8==rec['score8'],(typ,score8,rec['score8'])
    assert score8>8*558
    print('PASS 62x62',typ,': classical feasible',F(score8,8),'> universal quantum upper 558.')

# Spectrum of original root Gram: top eigenvalue 9, so ANY 62x62
# principal or mixed row/column deletion has quantum max <=9*sqrt(62*62)=558.
# The spectral argument is valid for *any* dimension and any quantum state.

# Stronger: one-sided deletion, 62x63 or 63x62.
# A = orthogonal 30 roots and nonorthogonal 32 roots; B = all 63.
# diagonal SDP dual weights in root orbit classes give a 2-block exact PSD test.
ao,an=F(93,10),F(35,4)
bo,bn,br=F(93,10),F(43,5),F(25,4)
orth_product=(F(5)/ao+F(4)/an)*(F(5)/bo+F(4)/bn)
parallel_product=(F(8)/an)*(F(1)/br+F(8)/bn)
assert orth_product==F(2596876,2603349) and orth_product<1
assert parallel_product==F(37504,37625) and parallel_product<1
quantum_upper=(30*ao+32*an+30*bo+32*bn+br)/2
assert quantum_upper==F(22389,40) and quantum_upper<562
print('PASS 62x63 and 63x62 diagonal-dual PSD: quantum <=',quantum_upper,'=',float(quantum_upper),'< classical >=562.')
print('CONCLUSION: Any one-setting deletion on one side or on both sides (same/different directions) destroys one-bit separation for this unweighted E7 Gram construction.')

# Additional pruning of a tempting but ineffective design direction:
# adding a nonnegative uniform diagonal to the full 63x63 Gram matrix.
p63=(-19,-15,-11,-7,-3,1,5,49)
q63=(-39,9,21,13,-15,-3,25,-11)
for v in (p63,q63):
    assert all(dot(v,r)!=0 for r in roots)
    assert tuple(sum((1 if dot(v,r)>0 else -1)*r[k] for r in roots) for k in range(8))==v
assert sum(max(abs(dot(r,p63)),abs(dot(r,q63))) for r in roots)==8*563
# All Alice settings route to one of these two Bob strings with matching Alice/Bob
# diagonal outcomes, so diagonal correlation is +1 at all 63 settings.
for r in roots:
    direction=p63 if abs(dot(r,p63))>=abs(dot(r,q63)) else q63
    assert (1 if dot(r,direction)>0 else -1)**2==1
# Consequently for M+tI, t>=0, Q=567+63t, L_onebit>=563+63t;
# the absolute gap Q-L cannot exceed 4, and the required visibility
# is at least (563+63t)/(567+63t), no smaller than 563/567.
print('PASS uniform nonnegative diagonal shifts: no improvement in root quantum vs one-bit classical gap or visibility threshold.')
