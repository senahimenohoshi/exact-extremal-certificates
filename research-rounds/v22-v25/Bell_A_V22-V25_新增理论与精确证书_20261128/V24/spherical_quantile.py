#!/usr/bin/env python3
"""Constructive numerical illustration of the rigorous sphere-quantile asymptotic theorem.
The proof is analytic (iid sphere projections + DKW/Glivenko-Cantelli).
This randomized script gives valid exact integer lower witnesses, not upper bounds.
"""
import random,math

def build(n, seed):
 rng=random.Random(seed)
 pts=[]
 for _ in range(n):
  a,b,c=(rng.gauss(0,1) for _ in range(3))
  z=math.hypot(a,b,c)
  pts.append((a/z,b/z))
 rx=sorted(range(n),key=lambda i:abs(pts[i][0]))
 ry=sorted(range(n),key=lambda i:abs(pts[i][1]))
 s=[0]*n;t=[0]*n
 for rank,i in enumerate(rx):s[i]=rank if pts[i][0]>0 else -rank
 for rank,i in enumerate(ry):t[i]=rank if pts[i][1]>0 else -rank
 assert sorted(map(abs,s))==list(range(n)) and sorted(map(abs,t))==list(range(n))
 plus=sorted(abs(a+b) for a,b in zip(s,t))
 minus=sorted(abs(a-b) for a,b in zip(s,t))
 value=sum(k*(plus[k]+minus[k]) for k in range(n))
 N=n*(n-1)*(2*n-1)//6
 upper=2*math.sqrt(2)*N
 return value,N,upper

if __name__=='__main__':
 for n in [30,100,300,1000,3000,10000]:
  best=max((build(n,27182818+k) for k in range(3)),key=lambda x:x[0])
  v,N,U=best
  m=n*(n-1);K=m*(n-2)
  beta=(v-m)/K
  print(f'n={n:5d} integer_onebit_lower={v:12d} / universal_upper={U:14.1f} ratio={v/U:.6f} beta_feasible={beta:.8f}',flush=True)
 print('asymptotic beta*=2*sqrt(2)/3=',2*math.sqrt(2)/3)
