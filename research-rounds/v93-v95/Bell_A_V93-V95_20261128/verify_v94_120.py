#!/usr/bin/env python3
"""Exact rational certificate for a two-subspace 120-point 7->8 rank witness.
No floating point or external dependencies. Input: V94_5copy_params.json.
"""
from fractions import Fraction as F
from collections import Counter
from math import isqrt
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
params=json.loads((ROOT/'V94_5copy_params.json').read_text())

def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def trans(A): return list(map(list,zip(*A)))
def eye(n=4): return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def Hh(v):
    v=list(map(F,v)); q=sum(x*x for x in v)
    if q==0:return eye()
    return [[F(int(i==j))-2*v[i]*v[j]/q for j in range(4)] for i in range(4)]
H=[[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]
D=[[-1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
B0=eye()+[[F(x,2) for x in row] for row in H]+[[F(x,2) for x in row] for row in mm(H,D)]
# Sanity check the actual 3 mutually unbiased orthonormal bases (4 lines each).
for i in range(3):
 for j in range(3):
  C=mm(B0[4*i:4*i+4], trans(B0[4*j:4*j+4]))
  for a in range(4):
   for b in range(4):
    if i==j: assert C[a][b]==int(a==b)
    else:assert abs(C[a][b])==F(1,2)

vectors=B0[:]
for triple in params['frames_reflections']:
    R=eye()
    for v in triple:R=mm(Hh(v),R)
    assert mm(R,trans(R))==eye()
    vectors+=mm(B0,trans(R))
assert len(vectors)==60
for v in vectors:assert sum(x*x for x in v)==1

def overlap(a,b):return sum(x*y for x,y in zip(a,b))
counts=Counter(overlap(a,b)**2 for a in vectors for b in vectors)
assert sum(counts.values())==3600 and all(F(0)<=x<=F(1) for x in counts)

S=10**12

def sqrt_down(x):
 assert x>=0
 return F(isqrt((x.numerator*S*S)//x.denominator),S)

def nested_down(zsq):
 return sqrt_down(1+sqrt_down(1-zsq))
energy_low=sum(c*nested_down(zsq) for zsq,c in counts.items())/3600
root2_low=sqrt_down(F(2))
energy2_low=(energy_low+root2_low)/2
ref=F(320,231)   # exact spherical distance energy in R^7
assert energy2_low>ref, (energy2_low, ref)
assert (energy2_low-ref) > F(1,100000), 'Unexpectedly small certified gap'
print('PASS: three 4D real mutually unbiased bases')
print('PASS: 4 explicit rational orthogonal rotations from 12 integer Householder vectors')
print('PASS: 60 rational unit directions / block; two orthogonal blocks => N=120 in R^8')
print('PASS: all 3600 ordered within-block pairs and exact rational norm constraints')
print('Distinct squared overlaps:',len(counts))
print('E_block strict lower =',float(energy_low))
print('E_120 strict lower =',float(energy2_low))
print('e_7 exact = 320/231 =',float(ref))
print('STRICT rational margin >',float(energy2_low-ref))
print('Certification grid = 10^-12, all inequalities integer-isqrt based')
(ROOT/'V94_VERIFIED_ENERGY.json').write_text(json.dumps({'N':120,'d':8,'distinct_squared_overlaps':len(counts),'energy_block_lower':str(energy_low),'energy_full_lower':str(energy2_low),'reference':'320/231','strict_gap_lower':str(energy2_low-ref)},indent=2))
