#!/usr/bin/env python3
"""INTEGER-ONLY certificate: an 8-dimensional quantum strategy beats the
one-bit classical D_n correlation Bell bound for EVERY integer n >= 20.

Derivation: n=20t+s, t>=1, 0<=s<20. Replicate the twenty 7-vectors t
or t+1 times. For those b_i, define
    S = sum_{i<j} (||b_i+b_j||+||b_i-b_j||), H=sum_i||b_i||^2.
The rank-seven quantum optimum is at least S^2/(2H).
The one-bit classical optimum is at most (sqrt(2)/3)*n*(n-1)*(2n-1).

For every norm ||v||, use floor(T*sqrt(sum v_i^2))/T as its rational lower
bound. For sqrt(2), use the rational upper bound AROOT/BROOT.
The resulting difference is a quartic polynomial in t. Substitution
u=t-1 yields FIVE STRICTLY POSITIVE INTEGER COEFFICIENTS in every s case.
No numerical solver, NumPy, symbolic algebra or floating point required.
"""
import json, math
from pathlib import Path

HERE=Path(__file__).resolve().parent.parent/'certificates'
X=json.loads((HERE/'witness_D20_d8.json').read_text())['integer_columns']
assert len(X)==20 and all(len(row)==7 for row in X)
T=10**10
AROOT=1414213563
BROOT=10**9
assert AROOT**2>2*BROOT**2

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def add(x,y):return [a+b for a,b in zip(x,y)]
def sub(x,y):return [a-b for a,b in zip(x,y)]
def lower_norm(v):return math.isqrt(dot(v,v)*T*T)

def poly_add(p,q):
 r=[0]*max(len(p),len(q))
 for i,x in enumerate(p):r[i]+=x
 for i,x in enumerate(q):r[i]+=x
 return r

def poly_scale(p,k):return [x*k for x in p]
def poly_mul(p,q):
 r=[0]*(len(p)+len(q)-1)
 for i,a in enumerate(p):
  for j,b in enumerate(q):r[i+j]+=a*b
 return r

def poly_shift_one(p):
 """coefficient list for p(1+u), ascending powers of u."""
 return [sum(p[j]*math.comb(j,i) for j in range(i,len(p))) for i in range(len(p))]

sq=[dot(x,x) for x in X]
selfroot=[lower_norm(x) for x in X]
f={(i,j):lower_norm(add(X[i],X[j]))+lower_norm(sub(X[i],X[j]))
   for i in range(20) for j in range(i+1,20)}
H0=sum(sq)
A=sum(f.values())+sum(selfroot)

print('ROOT BOUND: (1414213563/1000000000)^2 > 2 : PASS')
print('20 source rows; 7 integer coordinates each; rational length precision 1e-10.')
for eta_numer,eta_denom in [(1,1),(399,400)]:
 print(f'CHECK VISIBILITY eta = {eta_numer}/{eta_denom}')
 for s in range(20):
  h=[int(i<s) for i in range(20)]
  Hs=sum(h[i]*sq[i] for i in range(20))
  B=sum((h[i]+h[j])*F for (i,j),F in f.items())+sum((2*h[i]-1)*selfroot[i] for i in range(20))
  C=sum(h[i]*h[j]*F for (i,j),F in f.items())
  S=[C,B,A]
  H=[Hs,H0]
  n=[s,20]
  n_minus_1=[s-1,20]
  two_n_minus_1=[2*s-1,40]
  q=poly_mul(poly_mul(n,n_minus_1),two_n_minus_1)
  P=poly_add(poly_scale(poly_mul(S,S),3*BROOT*eta_numer),
             poly_scale(poly_mul(H,q),-2*AROOT*T*T*eta_denom))
  assert len(P)==5
  shifted=poly_shift_one(P)
  assert all(c>0 for c in shifted), (eta_numer,eta_denom,s,shifted)
  print(f'  s={s:02d}: PASS, all five coefficients of P_s(1+u) strictly positive')
print('THEOREM VERIFIED: for every n>=20, an 8x8 Clifford strategy at >= 99.75% visibility beats one-bit classical D_n.')
