#!/usr/bin/env python3
"""Pure rational certificate: 20 explicitly specified unit vectors in R^6
have antipodally-symmetrized Euclidean distance energy above M_5=48/35.
These define 20 qu-octit Clifford observables; this is a REAL-VECTOR rank
separation, not the unresolved full d=4 quantum no-go.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json
P=json.loads((Path(__file__).parent/'finite_rank6_20.json').read_text())['vectors']
assert len(P)==20 and all(len(x)==6 for x in P)
N=len(P);scale=10**12

def down_sqrt(x):
 assert x>=0
 return Q(isqrt((x.numerator*scale*scale)//x.denominator),scale)

def lower_pair(a,b):
 aa=sum(v*v for v in a);bb=sum(v*v for v in b)
 ab=abs(sum(v*w for v,w in zip(a,b)))
 L=isqrt(aa*bb*scale*scale)
 assert L>0
 zz=min(Q(1),Q(ab*scale,L))
 return down_sqrt(1+down_sqrt(1-zz*zz))

energy_low=Q(1,N)+Q(2,N*N)*sum((lower_pair(P[i],P[j]) for i in range(N) for j in range(i+1,N)),Q(0))
threshold=Q(48,35)
assert energy_low>threshold
print('V65: rank-6 witness with N=20 unit vectors; integer coordinates max',max(abs(t) for r in P for t in r))
print('exact rational energy lower=',energy_low)
print('decimal lower=',float(energy_low))
print('rank-5 unrestricted moment-constrained distance supremum=48/35=',float(threshold))
print('strict gap >=',float(energy_low-threshold))
print('ALL EXACT 20-POINT CERTIFICATES PASSED')
