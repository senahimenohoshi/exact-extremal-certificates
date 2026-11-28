import numpy as np,itertools
from collections import deque
from pathlib import Path
R=np.load(Path(__file__).with_name('orbits.npz'))['roots'].astype(int)
selA=list(range(1,63));selB=list(range(0,63));m=len(selA);n=len(selB)
rootlookup={min(tuple(r),tuple(-r)):i for i,r in enumerate(R)}
r0=R[0]
def dot(a,b):return int(a@b)
ort=[r for r in R[1:] if dot(r,r0)==0]
def reflect(x,v):
 d=dot(x,v);assert d%4==0
 return x-(d//4)*v
perms=[]
for v in ort:
 pa=[];sa=[];pb=[];sb=[]
 for sel,p,s in [(selA,pa,sa),(selB,pb,sb)]:
  for i in sel:
   z=reflect(R[i],v);j=rootlookup[min(tuple(z),tuple(-z))]
   p.append(sel.index(j));s.append(1 if np.all(R[j]==z) else -1)
 perms.append((pa,sa,pb,sb))
N=m*n;orb=np.full(N,-1,dtype=int);sg=np.zeros(N,dtype=int);valid=[];frustr=[]
for i in range(N):
 if orb[i]!=-1:continue
 q=deque([i]);fac={i:1};items=[];broken=False
 while q:
  t=q.popleft();items.append(t);a,b=divmod(t,n)
  for pa,sa,pb,sb in perms:
   u=pa[a]*n+pb[b];v=fac[t]*sa[a]*sb[b]
   if u in fac:
    if fac[u]!=v:broken=True
   else:fac[u]=v;q.append(u)
 if broken: id=-2-len(frustr);frustr.append((len(items),i))
 else:id=len(valid);valid.append((len(items),i))
 for t in items:orb[t]=id;sg[t]=fac[t]
G=np.array([[dot(R[i],R[j])/8 for j in selB] for i in selA])
print('valid classes',len(valid),valid,'frustration',len(frustr),frustr,'total',sum(z[0] for z in valid+frustr),flush=True)
for k,(num,t) in enumerate(valid):
 idx=orb==k; g=float(np.mean(G.ravel()[idx]*sg[idx]));print(k,'size',num,'target',g,'err',np.max(np.abs(G.ravel()[idx]-g*sg[idx])))
np.savez(Path(__file__).with_name('orbits_rect.npz'),orbit_idx=orb.reshape(m,n),factor=sg.reshape(m,n),G=G,classes=np.array(valid),frustrated=np.array(frustr),roots=R,selA=np.array(selA),selB=np.array(selB))
