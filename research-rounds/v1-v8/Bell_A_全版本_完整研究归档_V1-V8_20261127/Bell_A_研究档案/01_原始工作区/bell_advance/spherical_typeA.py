#!/usr/bin/env python3
"""Type A_{n-1}: spherical rank witnesses for one-bit Gram Bell bounds."""
import math,random

def centered_ranks(v):
  a=[None]*len(v)
  for k,i in enumerate(sorted(range(len(v)),key=lambda i:v[i])):
    a[i]=2*k-(len(v)-1)
  return a

def sample(n,seed):
 r=random.Random(seed)
 X=[]; Y=[]
 for _ in range(n):
  z=2*r.random()-1;phi=2*math.pi*r.random();rr=math.sqrt(1-z*z)
  X.append(rr*math.cos(phi));Y.append(rr*math.sin(phi))
 k=1/math.sqrt(2)
 S=centered_ranks(X);T=centered_ranks(Y)
 P=centered_ranks([(x+y)*k for x,y in zip(X,Y)])
 Q=centered_ranks([(x-y)*k for x,y in zip(X,Y)])
 F=sum(p*(s+t)+q*(s-t) for s,t,p,q in zip(S,T,P,Q))
 assert F%4==0,(n,F)
 val=F//4
 upper=n*(n*n-1)/(3*math.sqrt(2))
 assert val<=upper+1e-6
 return val,upper

if __name__=='__main__':
 for n in [3,4,6,10,20,50,100,300,1000,5000]:
  val,ub=sample(n,n+20261127)
  lower=ub-(1/math.sqrt(2)-.5)*n*(n-1)
  Q=n*n*(n-1)/4
  print(n, val, f'quantum={Q:.1f}',f'cauchy={ub:.2f}',f'proof lower={lower:.2f}',f'frac={val/ub:.6f}')
