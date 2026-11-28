#!/usr/bin/env python3
"""Operational sampler for the V20 E7 exact one-bit classical protocol.
Shared randomness chooses a 7-way rational lottery, a uniform D6-root
stabilizer element (23040 possibilities), and a global sign bit.
Alice transmits precisely ONE bit to Bob. No third-party dependencies.
The underlying probabilities are certified exactly by the two verifiers.
"""
import json,random
from pathlib import Path
from itertools import combinations
from collections import deque
ROOT=Path(__file__).resolve().parent
MODEL=json.loads((ROOT/'model_exact.json').read_text())
TICKETS=[374232,156270,1847835,617430,429379,669530,145852]
assert sum(TICKETS)==4_240_528

def root_generators():
 roots=[]
 for i,k in combinations(range(8),2):roots.append(tuple(2*((a==k)-(a==i)) for a in range(8)))
 for tr in combinations(range(7),3):
  s=set(tr)|{7};roots.append(tuple(1 if a in s else -1 for a in range(8)))
 def key(x):return min(x,tuple(-v for v in x))
 def dot(a,b):return sum(x*y for x,y in zip(a,b))
 lookup={key(r):i for i,r in enumerate(roots)}
 generators=[]
 for k in [13,14,15,16,17,28]:
  v=roots[k];assert dot(v,roots[0])==0
  p=[];sign=[]
  for x in roots[1:]:
   d=dot(x,v);assert d%4==0
   y=tuple(a-d//4*b for a,b in zip(x,v))
   z=lookup[key(y)]-1
   p.append(z);sign.append(0 if y==roots[z+1] else 1)
  generators.append((bytes(p),bytes(sign)))
 return generators

def group_elements():
 gens=root_generators()
 ident=bytes(range(62)); seen={ident:bytes(62)};queue=deque([ident])
 while queue:
  p=queue.popleft();sg=seen[p]
  for gp,gs in gens:
   np=bytes(gp[k] for k in p)
   ns=bytes(sg[i]^gs[p[i]] for i in range(62))
   if np not in seen:seen[np]=ns;queue.append(np)
   else:assert seen[np]==ns
 assert len(seen)==23040
 return list(seen.items())

class E7OneBitSimulator:
 def __init__(self,seed=None):
  self.rng=random.Random(seed)
  self.group=group_elements()
 def shared_randomness(self):
  t=self.rng.randrange(4_240_528);k=0
  for i,w in enumerate(TICKETS):
   if t<w:k=i;break
   t-=w
  h=self.group[self.rng.randrange(len(self.group))]
  global_flip=1 if self.rng.randrange(2)==0 else -1
  return (k,h,global_flip)
 def alice(self,shared,i):
  """Input i is an ORIGINAL E7 line index, 1..62 (line 0 deleted).
  Returns Alice binary output and the one-bit message."""
  t,(perm,sg),flip=shared;st=MODEL['strategies'][t]
  idx=perm[i-1]
  a=flip*(-1 if sg[i-1] else 1)*st['alice'][idx]
  msg=st['msg'][idx]
  return a,msg
 def bob(self,shared,j,msg):
  """Input j is an ORIGINAL line index, 1..62; msg in {0,1}."""
  t,(perm,sg),flip=shared;st=MODEL['strategies'][t]
  return flip*(-1 if sg[j-1] else 1)*st['bob'][msg][perm[j-1]]

if __name__=='__main__':
 sim=E7OneBitSimulator(seed=20261128)
 for (i,j) in [(1,1),(1,2),(13,14),(13,21)]:
  n=10000;s=0;ma=mb=0
  for _ in range(n):
   shared=sim.shared_randomness();a,msg=sim.alice(shared,i)
   b=sim.bob(shared,j,msg)
   s+=a*b;ma+=a;mb+=b
  print(f'root indices ({i},{j}): Monte Carlo E[ab]={s/n:.4f}; E[a]={ma/n:.4f}, E[b]={mb/n:.4f}')
 print('Samples are illustrative; the exact proof is verify_v20_stdlib.py.')
