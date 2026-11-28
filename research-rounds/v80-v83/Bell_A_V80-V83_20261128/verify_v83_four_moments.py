from collections import Counter
from fractions import Fraction as Q
from math import isqrt
import sys
sys.path.insert(0,'/mnt/data/Bell_A_V77_V79_20261128')
from verify_v77_v79 import POLY, power, trace, mul, fht
import numpy as np
A=[Q(1,8),Q(5,128),Q(21,1024),Q(429,32768),Q(2431,262144),Q(29393,4194304)]

def mom_sphere(dim,n):
 t=Q(1)
 for j in range(n):t*=Q(2*j+1,dim+2*j)
 return t

def case(r,m,s,J=3):
 q=1<<r;N=q*q
 T=[]
 for x in range(q):
  z=power(x,5,r);v=sum(trace(mul(1<<j,z,r),r)<<j for j in range(m))
  if v<s:T.append(x)
 d=len(T)
 v=np.zeros(N,dtype=np.int64)
 for x in T:v[x+(power(x,3,r)<<r)]=1
 w=fht(v)
 count=Counter(int(t)*int(t) for t in w)
 ms=[Q(sum(vv*kk**n for kk,vv in count.items()),N*d**(2*n)) for n in range(1,J+2)]
 ss=[mom_sphere(d-1,n) for n in range(1,J+1)]
 remain=1-sum(A[:J])
 # sqrt2 * [sum a_n*(spherical_moment - code_moment) - remaining*code_moment(J+1)] + code_moment(J+1)
 coeff=sum((A[i]*(ss[i]-ms[i]) for i in range(J)),Q(0))-remain*ms[J]
 constant=ms[J]
 lowroot=Q(isqrt(2*10**120),10**60)
 hi=lowroot+Q(1,10**60)
 lower=constant+coeff*(lowroot if coeff>=0 else hi)
 print(f'r={r} d={d} N={N} J={J} gap lower={float(lower):.12g} POSITIVE={lower>0}')
 return lower
if __name__=='__main__':
 for r,m,s in [(5,3,7),(6,4,15),(7,5,31),(8,6,63),(9,6,63)]:
  for J in [2,3,4]:case(r,m,s,J)
