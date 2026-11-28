"""Diagnostic orbit classification of signed line-pairs of small simply laced root systems."""
from itertools import combinations,product
from collections import deque

def A(n):
 return [tuple(int(k==j)-int(k==i) for k in range(n)) for i,j in combinations(range(n),2)]
def D(n):
 R=[]
 for i,j in combinations(range(n),2):
  R.append(tuple(int(k==i)+int(k==j) for k in range(n)))
  R.append(tuple(int(k==i)-int(k==j) for k in range(n)))
 return R
def E8():
 R=[]
 for i,j in combinations(range(8),2):
  R.append(tuple(2*(int(k==i)+int(k==j)) for k in range(8)))
  R.append(tuple(2*(int(k==i)-int(k==j)) for k in range(8)))
 for s in product((-1,1),repeat=7):
  ss=s+(1,)
  if sum(x<0 for x in ss)%2==0:R.append(ss)
 return R

def scan(R,name):
 n=len(R);dot=lambda a,b:sum(x*y for x,y in zip(a,b));neg=lambda x:tuple(-v for v in x); key=lambda x:min(x,neg(x))
 lookup={key(r):i for i,r in enumerate(R)}
 assert len(lookup)==n
 # Greedy small generating reflection set, may not generate full Weyl, so use all roots
 gen=[]
 for r in R:
  p=[];f=[]
  for s in R:
   z=dot(r,s);assert (2*z)%dot(r,r)==0
   t=tuple(v-(2*z//dot(r,r))*w for v,w in zip(s,r))
   k=lookup[key(t)];p.append(k);f.append(1 if R[k]==t else -1)
  gen.append((p,f))
 orb=[-1]*(n*n);factor=[0]*(n*n);classes=[]
 for st in range(n*n):
  if orb[st]!=-1:continue
  seen={st:1};q=deque([st]);bad=False
  while q:
   u=q.popleft();i,j=divmod(u,n)
   for p,f in gen:
    v=p[i]*n+p[j];sg=seen[u]*f[i]*f[j]
    if v in seen:
     if seen[v]!=sg:bad=True
    else:seen[v]=sg;q.append(v)
  k=len(classes)
  for u,sg in seen.items():orb[u]=k;factor[u]=sg
  classes.append((len(seen),bad, dot(R[st//n],R[st%n])*2//dot(R[0],R[0])))
 nnon=sum(dot(r,s)!=0 for i,r in enumerate(R) for j,s in enumerate(R) if i!=j)
 print(name,'n=',n,'classes=',classes,'expected nonorth',nnon,flush=True)
 return classes
if __name__=='__main__':
 for n in range(3,8):scan(A(n),f'A{n-1}')
 for n in range(4,9):scan(D(n),f'D{n}')
 scan(E8(),'E8')
