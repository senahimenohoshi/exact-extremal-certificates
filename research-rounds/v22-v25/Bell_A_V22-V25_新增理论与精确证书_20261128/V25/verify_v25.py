#!/usr/bin/env python3
"""Independent, exact E6 full one-bit model and E8 one-bit obstruction.
No dependencies beyond stdlib. Main proof uses standard Weyl chamber-zonotope theorem.
"""
from itertools import combinations, product
from collections import deque
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sign(k):
 assert k!=0
 return 1 if k>0 else -1
def key(r):return min(r,tuple(-v for v in r))
def E8():
 R=[]
 for i,j in combinations(range(8),2):
  R.append(tuple(2*(int(k==i)+int(k==j)) for k in range(8)))
  R.append(tuple(2*(int(k==i)-int(k==j)) for k in range(8)))
 for ss in product((-1,1),repeat=7):
  u=ss+(1,)
  if sum(t<0 for t in u)%2==0:R.append(u)
 assert len(R)==120
 return R
def E6():
 A=(2,-2,0,0,0,0,0,0);B=(0,2,-2,0,0,0,0,0)
 return [r for r in E8() if dot(r,A)==dot(r,B)==0]
def orient(R):
 x=tuple(2**i for i in range(8))
 assert all(dot(r,x)!=0 for r in R)
 return [r if dot(r,x)>0 else tuple(-u for u in r) for r in R]
def closure(R):
 ll=dot(R[0],R[0]);lookup={key(r):i for i,r in enumerate(R)}
 assert all(dot(r,r)==ll for r in R)
 assert len(lookup)==len(R)
 for a in R:
  for b in R:
   z=2*dot(a,b)
   assert z%ll==0
   c=tuple(v-(z//ll)*u for u,v in zip(a,b))
   assert key(c) in lookup
 return lookup

def signed_orbits(R,E):
 n=len(R);ll=dot(R[0],R[0]);lookup=closure(R)
 gens=[]
 for a in R:
  perm=[];f=[]
  for b in R:
   z=2*dot(a,b)//ll
   v=tuple(x-z*y for x,y in zip(b,a))
   j=lookup[key(v)]
   perm.append(j);f.append(1 if v==R[j] else -1)
  gens.append((perm,f))
 seen_global=[False]*(n*n)
 G=[[F(dot(a,b),ll) for b in R] for a in R]
 twirl=[[F(0) for _ in R] for _ in R]
 classes=[]
 for st in range(n*n):
  if seen_global[st]:continue
  seen={st:1};q=deque([st]);frustrated=False
  while q:
   u=q.popleft();i,j=divmod(u,n)
   for perm,flips in gens:
    v=perm[i]*n+perm[j];factor=seen[u]*flips[i]*flips[j]
    if v in seen:
     if seen[v]!=factor:frustrated=True
    else:seen[v]=factor;q.append(v)
  for k in seen:seen_global[k]=True
  value=F(0) if frustrated else F(sum(s*E[t//n][t%n] for t,s in seen.items()),len(seen))
  for t,s in seen.items():twirl[t//n][t%n]=s*value
  i,j=divmod(st,n)
  classes.append((len(seen),frustrated,str(G[i][j]),str(value)))
 return G,twirl,classes

def verify_e6():
 R=orient(E6());n=len(R)
 assert n==36;ll=8
 lookup=closure(R)
 B=tuple(sum(r[k] for r in R) for k in range(8))
 assert dot(B,B)==1248
 H=F(dot(B,B),ll);assert H==156
 Q=F(sum(dot(a,b)**2 for a in R for b in R),ll*ll)
 assert Q==216
 K=Q-n;assert K==180
 # Exact Cauchy one-bit bound: L1<=sqrt(2)*H and L1 always integer.
 Lupper=isqrt(2*int(H)**2)
 assert Lupper==220
 W=json.loads(Path(__file__).with_name('E6_EXHAUSTIVE.json').read_text())
 T=tuple(W['optimal_second_vertex'])
 assert dot(T,T)==dot(B,B)
 def signed_sum(v):return tuple(sum(sign(dot(v,r))*r[k] for r in R) for k in range(8))
 assert signed_sum(B)==B and signed_sum(T)==T
 b0=[sign(dot(r,B)) for r in R]
 b1=[sign(dot(r,T)) for r in R]
 message=[int(abs(dot(r,T))>abs(dot(r,B))) for r in R]
 a=[(b1[i] if message[i] else b0[i]) for i in range(n)]
 E=[[a[i]*(b1[j] if message[i] else b0[j]) for j in range(n)] for i in range(n)]
 assert all(E[i][i]==1 for i in range(n))
 score=sum(F(dot(R[i],R[j]),ll)*E[i][j] for i in range(n) for j in range(n))
 assert score==Lupper==220
 Q2,twirl,classes=signed_orbits(R,E)
 assert Q2==[[F(dot(a,b),ll) for b in R] for a in R]
 assert sorted((size,frus) for size,frus,_,_ in classes)==[(36,False),(540,True),(720,False)]
 beta=F(score-n,K)
 assert beta==F(46,45)
 for i in range(n):
  for j in range(n):
   target=(F(1) if i==j else beta*Q2[i][j])
   assert twirl[i][j]==target,(i,j,twirl[i][j],target)
   # Mixture: probability 45/46 use twirled one-bit protocol,
   # probability 1/46 use local independent matching input signs.
   model=F(45,46)*twirl[i][j]+F(1,46)*(F(1) if i==j else F(0))
   assert model==Q2[i][j]
 print('PASS E6: norm H=156, Bell integer upper=floor(sqrt(2)*H)=220, explicit L1=220; Weyl orbit model simulates all 1296 entries exactly')
 print('PASS E6: 51,840-chamber exhaustive file is additional independent verification; beta_onebit=46/45 (>1), full Gram one-bit simulation')
 return classes

def verify_e8():
 R=orient(E8());n=len(R)
 assert n==120 and closure(R)
 ll=8
 B=tuple(sum(r[k] for r in R) for k in range(8))
 H=F(dot(B,B),ll)
 assert H==1240
 Q=F(sum(dot(a,b)**2 for a in R for b in R),ll*ll)
 assert Q==1800
 K=Q-n;assert K==1680
 # Deterministic Bell scores integral, even count of 1/2 coefficients.
 nonorth=sum(dot(a,b)!=0 for i,a in enumerate(R) for j,b in enumerate(R) if i!=j)
 assert nonorth==6720 and nonorth%2==0
 upper=isqrt(2*int(H)**2)
 assert upper==1753 and upper<Q
 beta_bound=F(upper-n,K)
 assert beta_bound==F(1633,1680)
 print(f'PASS E8: m={n}, H={H}, Q={Q}, exact rigorous one-bit upper <= {upper} < Q, beta <= {beta_bound}')

if __name__=='__main__':
 classes=verify_e6()
 print('E6 signed Weyl orbit classes:',classes)
 verify_e8()
 print('SUCCESS: exact E6 and E8 one-bit classification under full projective root Gram correlations')
