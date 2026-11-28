#!/usr/bin/env python3
"""Independent exact integer score identities for sphere-coupled signed permutations."""
from itertools import combinations
from spherical_quantile import build
# Construct independently with a separate seed, verify that the order statistic
# rearrangement score really equals the original 1-bit D_n Bell formula.
import random,math

def witness(n,seed):
 rng=random.Random(seed)
 v=[]
 for i in range(n):
  x,y,z=(rng.gauss(0,1) for _ in range(3))
  u=math.sqrt(x*x+y*y+z*z)
  v.append((x/u,y/u))
 s=[0]*n;t=[0]*n
 for k,i in enumerate(sorted(range(n),key=lambda i:abs(v[i][0]))):s[i]=k if v[i][0]>0 else -k
 for k,i in enumerate(sorted(range(n),key=lambda i:abs(v[i][1]))):t[i]=k if v[i][1]>0 else -k
 return s,t

for n in [4,9,18,30,100]:
 s,t=witness(n,112358)
 assert sorted(map(abs,s))==list(range(n)) and sorted(map(abs,t))==list(range(n))
 ord_score=sum(k*(p+q) for k,(p,q) in enumerate(zip(sorted(abs(x+y) for x,y in zip(s,t)),sorted(abs(x-y) for x,y in zip(s,t)))))
 direct_score=sum(max(abs(s[i]+s[j]),abs(t[i]+t[j]))+max(abs(s[i]-s[j]),abs(t[i]-t[j])) for i,j in combinations(range(n),2))
 assert ord_score==direct_score,(n,ord_score,direct_score)
 N=n*(n-1)*(2*n-1)//6
 assert ord_score < 3*N and ord_score<=math.floor(2*math.sqrt(2)*N+1e-9)
 print('PASS',n,'exact Bell objective = exact signed-permutation order-statistic objective =',direct_score)
print('All finite certificates PASS; asymptotic existence requires separate written analytic proof.')
