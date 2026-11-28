#!/usr/bin/env python3
"""Completely exact standard-library certificates for small-integer witnesses.
13 vectors with coords <= 8 separate real ranks 4 and 5;
20 vectors with coords <= 9 separate real ranks 5 and 6.
Both with equal weights and moment norm 1 after normalization.
"""
import json
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
root=Path(__file__).resolve().parent
precision=10**12

def floor_sqrt(x):
    assert x>=0
    return Q(isqrt((x.numerator*precision*precision)//x.denominator),precision)

def low_kern(a,b):
    n1=sum(v*v for v in a);n2=sum(v*v for v in b)
    t=abs(sum(x*y for x,y in zip(a,b)))
    denominator_lo=isqrt(n1*n2*precision*precision)
    z_up=min(Q(1),Q(t*precision,denominator_lo))
    return floor_sqrt(1+floor_sqrt(1-z_up*z_up))

for f,expected_dim,N,benchmark,limit in [
    ('small_rank5_13.json',5,13,Q(640,471),8),
    ('small_rank6_20.json',6,20,Q(48,35),9)]:
    P=json.loads((root/f).read_text())['vectors']
    assert len(P)==N and all(len(v)==expected_dim for v in P)
    assert max(abs(t) for v in P for t in v)<=limit
    assert all(sum(x*x for x in v)>0 for v in P)
    s=sum((low_kern(P[i],P[j]) for i in range(N) for j in range(i+1,N)),Q(0))
    energy=Q(1,N)+Q(2,N*N)*s
    assert energy>benchmark
    print(f'{f}: energy >= {energy} ~ {float(energy):.12f}; benchmark upper={float(benchmark):.12f}; strict gap>={float(energy-benchmark):.12f}')
print('BOTH SMALL-INTEGER CERTIFICATES PASSED')
