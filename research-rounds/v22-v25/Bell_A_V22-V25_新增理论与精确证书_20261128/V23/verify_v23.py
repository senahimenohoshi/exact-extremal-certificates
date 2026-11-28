#!/usr/bin/env python3
"""Exact rational/integer D_n hierarchy certificate, n=4..18, plus ADE 2/3 diagnostic.
Standalone standard library; source inputs reproduce V1 root witnesses and lattice bound.
Finite Weyl pair-orbit scan is tested for n=4..8 (proof uses abstract D_n Weyl action).
"""
from itertools import combinations,product
from fractions import Fraction as F
from collections import deque
from math import isqrt
WITNESSES = {
4:(1,-3,2,0),
5:(0,-3,4,-2,1),
6:(0,-3,-5,4,2,-1),
7:(-3,-6,2,-1,5,-4,0),
8:(0,7,-5,2,6,-4,1,-3),
9:(4,-1,-8,5,-7,-3,6,0,2),
10:(9,2,8,-1,7,-5,6,0,-3,-4),
11:(10,8,1,-9,0,-3,6,-7,5,-2,4),
12:(-1,-6,-10,-3,-11,-8,9,7,4,-5,0,2),
13:(4,2,-9,11,-10,12,3,6,-7,-8,0,5,-1),
14:(0,5,-9,13,6,-8,-11,12,-10,2,7,3,-4,-1),
15:(11,-2,1,7,14,12,-10,13,8,-9,-4,3,-5,0,-6),
16:(0,15,5,14,8,-10,-7,13,-12,-1,11,3,-9,6,-4,-2),
17:(-11,-16,-5,3,14,-4,8,13,-15,12,-10,-7,-2,0,9,-6,1),
18:(0,-14,-13,16,1,-12,17,-3,9,15,-11,4,8,-10,-5,6,-2,-7),
}
AB={4:(2,3),5:(2,3),6:(2,3),7:(12,17)}
AB.update({n:(5,7) for n in range(8,18)});AB[18]=(12,17)
DOT=lambda x,y:sum(a*b for a,b in zip(x,y))
sign=lambda t:1 if t>=0 else -1

def dn_roots(n):
 R=[]
 for i,j in combinations(range(n),2):
  R.append(tuple(int(k==i)+int(k==j) for k in range(n)))
  R.append(tuple(int(k==i)-int(k==j) for k in range(n)))
 return R

def bound(n,a,b):
 N=n*(n-1)*(2*n-1)//6
 delta=sum(min((b*i)%a,(-b*i)%a)**2 for i in range(n))
 return ((2*a*a+b*b)*N-delta)//(a*b),N,delta

def projection_data(n,t):
 R=dn_roots(n);m=len(R)
 assert m==n*(n-1) and all(DOT(r,r)==2 for r in R)
 s=tuple(range(n))
 assert sorted(map(abs,t))==list(range(n))
 b0=[sign(DOT(r,s)) for r in R];b1=[sign(DOT(r,t)) for r in R]
 assert all(DOT(r,s)!=0 and DOT(r,t)!=0 for r in R)
 # Every Weyl zonotope vertex must be its own chamber-sign sum /2.
 def signed_sum(b):return tuple(sum(b[j]*R[j][k] for j in range(m)) for k in range(n))
 assert signed_sum(b0)==tuple(2*z for z in s)
 assert signed_sum(b1)==tuple(2*z for z in t)
 # Alice chooses the higher-absolute scalar product. Alice output matches
 # Bob's same-setting response for chosen bit, so all diagonals equal +1.
 msg=[int(abs(DOT(r,t))>abs(DOT(r,s))) for r in R]
 A=[(b1 if msg[i] else b0)[i] for i in range(m)]
 assert all(A[i]*(b1 if msg[i] else b0)[i]==1 for i in range(m))
 # All integer scoring; no 1/2 loss of precision for total Bell objective.
 score2=sum(DOT(R[i],R[j])*A[i]*(b1 if msg[i] else b0)[j]
            for i in range(m) for j in range(m))
 assert score2%2==0
 L=score2//2
 # E7-style invariant coordinates: diagonal m, all nonzero off +/-1/2.
 T=sum(sign(DOT(R[i],R[j]))*A[i]*(b1 if msg[i] else b0)[j]
       for i in range(m) for j in range(m) if i!=j and DOT(R[i],R[j])!=0)
 assert m+F(T,2)==L
 K=m*(n-2)
 assert sum(DOT(R[i],R[j])!=0 for i in range(m) for j in range(m) if i!=j)==4*K
 beta=F(L-m,K)
 assert beta==F(T,2*K)
 # Local optimal chamber strategy produces an exact 2/3 point.
 Tlocal=sum(sign(DOT(R[i],R[j]))*b0[i]*b0[j]
            for i in range(m) for j in range(m) if i!=j and DOT(R[i],R[j]))
 assert Tlocal==F(4*K*1,3) # 4K is divisible by 3 for n>=4
 Llocal=m+F(Tlocal,2)
 assert Llocal==F(n*(n-1)*(2*n-1),3)
 assert F(Llocal-m,K)==F(2,3)
 assert L==sum(max(abs(DOT(r,s)),abs(DOT(r,t))) for r in R)
 return m,L,beta,Llocal,K,T,msg,A,b0,b1

def scan_dn_orbits(n):
 # Independent exact pair-orbit diagnostic for small n only; not the theorem's proof.
 R=dn_roots(n);m=len(R);norm=2
 key=lambda x:min(x,tuple(-v for v in x));ri={key(r):i for i,r in enumerate(R)}
 gens=[]
 for alpha in R:
  p=[];sg=[]
  for r in R:
   z=DOT(r,alpha)
   v=tuple(x-z*y for x,y in zip(r,alpha))
   k=ri[key(v)];p.append(k);sg.append(1 if v==R[k] else -1)
  gens.append((p,sg))
 seen_global=[False]*(m*m);orbits=[]
 for st in range(m*m):
  if seen_global[st]:continue
  d={st:1};q=deque([st]);frust=False
  while q:
   u=q.popleft();i,j=divmod(u,m)
   for p,sg in gens:
    v=p[i]*m+p[j];s=d[u]*sg[i]*sg[j]
    if v in d:
     if d[v]!=s:frust=True
    else:d[v]=s;q.append(v)
  for v in d:seen_global[v]=True
  i,j=divmod(st,m)
  orbits.append((len(d),frust,DOT(R[i],R[j])))
 assert sum(z[0] for z in orbits)==m*m
 valid=[(size,val) for size,broken,val in orbits if not broken]
 assert sorted(valid)==sorted([(m,2),(4*m*(n-2),1)]),(n,orbits)
 assert all(val==0 for size,broken,val in orbits if broken)
 return orbits

def run():
 print('n  m  L_0  L_1  Q  beta_1  b_1>=1  proof')
 rows=[]
 for n,t in WITNESSES.items():
  m,L,beta,L0,K,T,msg,A,b0,b1=projection_data(n,t)
  u,N,delta=bound(n,*AB[n]);assert u==L,(n,u,L)
  quantum=n*(n-1)**2
  assert m+K==quantum
  if n<=9: assert beta>=1
  else: assert beta<1
  rows.append({'n':n,'settings':m,'zero_bit_bound':int(L0),'one_bit_bound':L,
     'quantum':quantum,'one_bit_beta':str(beta),'delta':delta,
     'a':AB[n][0],'b':AB[n][1], 'witness_t':t})
  print(f'{n:2d} {m:3d} {int(L0):4d} {L:5d} {quantum:5d} {str(beta):>10s} {str(beta>=1):>7s} PASS')
 for n in [4,5,6,7,8]:
  classes=scan_dn_orbits(n)
  print('PASS signed pair orbit D'+str(n)+': '+str(classes))
 print('THEOREM: D_n full ideal root Gram correlation is 1-bit simulable for n=4..9; for every n>=10 it is not (V1 exact/cauchy upper)')
 print('THEOREM: D_n exact diagonal-preserving 1-bit thresholds n=10..18 as listed; universal 0-bit beta=2/3')
 import json
 from pathlib import Path
 Path(__file__).with_name('V23_DN_THRESHOLDS.json').write_text(json.dumps(rows,indent=2)+'\n')

if __name__=='__main__':run()
