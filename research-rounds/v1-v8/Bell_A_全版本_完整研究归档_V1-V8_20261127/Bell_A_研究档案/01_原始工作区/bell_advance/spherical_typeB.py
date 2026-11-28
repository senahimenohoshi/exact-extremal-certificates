#!/usr/bin/env python3
"""Normalized type-B_n root directions: spherical signed-rank one-bit witnesses."""
import math,random

def ranked(v):
 a=[None]*len(v)
 for k,i in enumerate(sorted(range(len(v)),key=lambda i:abs(v[i]))):
  a[i]=(1+math.sqrt(2)*k)*(1 if v[i]>=0 else -1)
 return a

def sample(n,seed):
 rng=random.Random(seed)
 X=[];Y=[]
 for _ in range(n):
  z=2*rng.random()-1;ph=2*math.pi*rng.random();r=math.sqrt(1-z*z)
  X.append(r*math.cos(ph)); Y.append(r*math.sin(ph))
 k=1/math.sqrt(2)
 S=ranked(X);T=ranked(Y)
 P=ranked([(x+y)*k for x,y in zip(X,Y)])
 Q=ranked([(x-y)*k for x,y in zip(X,Y)])
 value=sum(p*(s+t)+q*(s-t) for p,q,s,t in zip(P,Q,S,T))/2
 H=n+math.sqrt(2)*n*(n-1)+n*(n-1)*(2*n-1)/3
 upper=math.sqrt(2)*H
 assert value<=upper+1e-5
 return value,upper

if __name__=='__main__':
 for n in [2,4,10,20,50,100,1000,5000]:
  score,upper=sample(n,20261127+n)
  lower=upper-(math.sqrt(2)-1)*n*n
  print(n,'random witness',round(score,3),'Cauchy',round(upper,3),'E expectation',round(lower,3),'Q',n**3)
