#!/usr/bin/env python3
"""Exact rational interval certificate: trace norm metric fails conditional negative type
on 8 real 4x4 traceless symmetric involutions.
Uses only Python stdlib, 4x4 determinants, isqrt and Fraction.
"""
import json,itertools,math
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def matmul(A,B):return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def tr(A):return sum(A[i][i] for i in range(4))
def trans(A):return [[A[j][i] for j in range(4)] for i in range(4)]
def diag(v):return [[F(v[i] if i==j else 0) for j in range(4)] for i in range(4)]
I=diag([1,1,1,1]); S=diag([1,1,-1,-1]);
def exact_rotations(seq):
 U=I
 for a,b,s in seq:
  t=F(s);cs=(1-t*t)/(1+t*t);sn=2*t/(1+t*t)
  G=I
  G=[r.copy() for r in I];G[a][a]=cs;G[b][b]=cs;G[a][b]=-sn;G[b][a]=sn
  U=matmul(U,G)
 assert matmul(U,trans(U))==I
 A=matmul(matmul(U,S),trans(U))
 assert matmul(A,A)==I and tr(A)==0 and A==trans(A)
 return A

def determinant(A):
 out=F(0)
 for p in itertools.permutations(range(4)):
  inversions=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
  v=math.prod(A[i][p[i]] for i in range(4))
  out+= -v if inversions%2 else v
 return out

def sqrt_floor(x,Q):
 assert x>=0
 return math.isqrt((x.numerator*Q*Q)//x.denominator)

def distance_interval(A,B,Q):
 K=[[A[i][j]-B[i][j] for j in range(4)] for i in range(4)]
 t2=tr(matmul(K,K))/2
 p=determinant(K)
 assert t2>=0 and p>=0
 inner_low=sqrt_floor(p,Q)
 lo=sqrt_floor(t2+F(2*inner_low,Q),Q)
 hi=sqrt_floor(t2+F(2*(inner_low+1),Q),Q)+1
 # nuclear trace norm /4 for eigenvalues paired ±a,±b
 return lo,hi # denominator 2Q

def main():
 data=json.loads((ROOT/'CND_DISCOVERY.json').read_text())
 mats=[exact_rotations(seq) for seq in data['rotations']]
 weights=data['signed_coefficients']; assert len(mats)==len(weights)==8 and sum(weights)==0
 Q=10**10; numer=0; maxp=0
 for i in range(len(mats)):
  for j in range(i+1,len(mats)):
   lo,hi=distance_interval(mats[i],mats[j],Q)
   mult=2*weights[i]*weights[j]
   numer+=mult*(lo if mult>=0 else hi)
   maxp+=mult*(hi if mult>=0 else lo)
 assert numer>0
 print('8 real symmetric 4x4 involutions, all exact rational matrices')
 print('coefficients sum',sum(weights),'lower integer numerator',numer,'denominator',2*Q)
 print('CERTIFIED POSITIVE CND QUADRATIC LOWER',F(numer,2*Q))
 print('CERTIFIED UPPER',F(maxp,2*Q))
 print('PASS: Schatten-1 trace-distance kernel is not CND on these 8 matrices')

if __name__=='__main__':main()
