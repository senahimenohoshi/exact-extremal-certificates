#!/usr/bin/env python3
"""Independent direct finite-group enumeration: no orbit-projection formula.
Checks 7-weight one-bit model on each of 12 orbit representatives."""
from itertools import combinations
from collections import deque
from fractions import Fraction as F
import json
from pathlib import Path
root=Path(__file__).resolve().parent
model=json.loads((root/'model_exact.json').read_text())
roots=[]
for i,k in combinations(range(8),2):roots.append(tuple(2*((a==k)-(a==i)) for a in range(8)))
for tr in combinations(range(7),3):
 s=set(tr)|{7};roots.append(tuple(1 if a in s else -1 for a in range(8)))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def key(r):return min(r,tuple(-t for t in r))
lookup={key(r):i for i,r in enumerate(roots)}
generators=[]
for k in [13,14,15,16,17,28]:
 v=roots[k]
 assert dot(v,roots[0])==0
 p=[];s=[]
 for x in roots[1:]:
  t=dot(x,v);assert t%4==0
  y=tuple(a-t//4*b for a,b in zip(x,v))
  z=lookup[key(y)]-1
  p.append(z)
  s.append(0 if tuple(roots[z+1])==y else 1)
 generators.append((bytes(p),bytes(s)))
ident=bytes(range(62));zeros=bytes(62)
seen={ident:zeros};q=deque([ident])
while q:
 p=q.popleft();s=seen[p]
 for gp,gs in generators:
  np=bytes(gp[t] for t in p)
  ns=bytes((s[i]^gs[p[i]]) for i in range(62))
  if np not in seen:
   seen[np]=ns;q.append(np)
  else:assert seen[np]==ns
assert len(seen)==23040,len(seen)
print('PASS direct enumeration of 23040 signed root-line transformations')

# These are one member per signed orbital. Separately check they cover all matrix pairs
# by considering all group images (without any orbit-sign BFS).
orbreps=[];already=set()
for t in range(62*62):
 if t in already:continue
 i,j=divmod(t,62)
 items=set()
 for p,s in seen.items():items.add(p[i]*62+p[j])
 assert not (items & already)
 already.update(items)
 orbreps.append((i,j,len(items)))
assert len(already)==62*62
assert len(orbreps)==12
print('PASS orbit partition independently generated:',[o[2] for o in orbreps])
weights=[F(x) for x in model['weights_exact']]
for i,k,n in orbreps:
 got=F(0)
 for w,st in zip(weights,model['strategies']):
  B=st['bob'];A=st['alice'];msgs=st['msg'];total=0
  for p,s in seen.items():
   ii,jj=p[i],p[k]
   sign=(-1 if s[i]^s[k] else 1)
   total+=sign*A[ii]*B[msgs[ii]][jj]
  got+=w*F(total,23040)
 expected=F(dot(roots[i+1],roots[k+1]),8)
 assert got==expected,(i,k,n,got,expected)
 print('PASS representative',i,k,'size',n,'value',got)
print('CERTIFIED: exact 23040-element group average of seven one-bit strategies matches E7 Gram table in all 12 orbital classes.')
