from collections import deque
from itertools import combinations
import json
from pathlib import Path
R=[]
for i,j in combinations(range(8),2):R.append(tuple(2*((k==j)-(k==i)) for k in range(8)))
for tri in combinations(range(7),3):
 P=set(tri)|{7};R.append(tuple(1 if k in P else -1 for k in range(8)))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def line(x):return min(x,tuple(-a for a in x))
rep={line(r):i for i,r in enumerate(R)}
moves=[]
for root in R:
 p=[];sg=[]
 for x in R:
  d=dot(x,root); assert d%4==0
  v=tuple(xx-(d//4)*yy for xx,yy in zip(x,root))
  k=rep[line(v)];p.append(k);sg.append(1 if v==R[k] else -1)
 moves.append((p,sg))
orb=[None]*3969
summary=[]
for start in range(3969):
 if orb[start] is not None:continue
 q=deque([start]); vals={start:1}; frustrated=False
 while q:
  u=q.popleft();i,j=divmod(u,63)
  for p,sg in moves:
   nxt=p[i]*63+p[j];v=vals[u]*sg[i]*sg[j]
   if nxt in vals:
    if vals[nxt]!=v: frustrated=True
   else:vals[nxt]=v;q.append(nxt)
 k=len(summary)
 for t,s in vals.items():orb[t]=(k,s)
 summary.append((len(vals),frustrated,F'{dot(R[start//63],R[start%63])/8:.3f}',start))
print('full-group signed orbit classes',summary,'sum',sum(c[0] for c in summary))
json.dump({'classes':summary},open(Path(__file__).with_name('full_group_orbits.json'),'w'),indent=2)
