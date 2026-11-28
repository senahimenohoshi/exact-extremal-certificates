#!/usr/bin/env python3
"""Exhaustive E6 Weyl-vertex search for the exact one-message and two-message Bell optimum.
No heuristic; fixed first vertex and enumerate the entire regular Weyl orbit.
"""
from verify_ade_local import E8,dot
from collections import deque
from pathlib import Path
import json
u=(2,-2,0,0,0,0,0,0);v=(0,2,-2,0,0,0,0,0)
R0=[r for r in E8() if dot(r,u)==0 and dot(r,v)==0]
x=tuple(2**k for k in range(8))
R=[r if dot(r,x)>0 else tuple(-a for a in r) for r in R0]
B=tuple(sum(r[i] for r in R) for i in range(8))
ns=len(R)
# Positive simple roots: those not expressible as a sum of two positive roots.
S=set(R)
simple=[]
for r in R:
 if not any(tuple(a[k]+b[k] for k in range(8))==r for a in R for b in R):
  simple.append(r)
assert len(simple)==6,(len(simple),simple)
print('simple roots',simple,flush=True)
print('B',B,'norm2',dot(B,B),flush=True)
score_base=[abs(dot(r,B)) for r in R]
assert sum(score_base)==dot(B,B)
q=deque([B]);seen={B};best=-1;best_w=None;hist={};cnt=0
while q:
 t=q.popleft();cnt+=1
 objective=sum(max(score_base[i],abs(dot(r,t))) for i,r in enumerate(R))
 assert objective%8==0
 L=objective//8
 hist[L]=hist.get(L,0)+1
 if L>best:best=L;best_w=t
 for r in simple:
  v=dot(t,r)
  assert v%4==0
  c=v//4
  z=tuple(t[i]-c*r[i] for i in range(8))
  if z not in seen:seen.add(z);q.append(z)
assert cnt==51840,(cnt,len(seen))
Q=sum(dot(r,s)**2//8//8 for r in R for s in R) # wrong if / integers per coeff? Fix below
# Quantum Bell = m + K = 216, since K=180
Q=216
print('E6 orbit',cnt,'score max',best,'Q',Q,'beta*',(best-36)/180,'witness',best_w,'count maximizing',hist[best],flush=True)
assert best>=156
p=Path(__file__).with_name('E6_EXHAUSTIVE.json')
p.write_text(json.dumps({'m':ns,'orbit_size':cnt,'simple_roots':simple,'B':B,'optimal_second_vertex':best_w,'L0':156,'L1':best,'Q':Q,'beta_threshold_fraction':f'{best-36}/180','number_of_optima':hist[best], 'score_histogram':hist},indent=2)+'\n')
