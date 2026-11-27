#!/usr/bin/env python3
"""Exact integer certificates: rank-six vector Bell violation for every D_n, n >=20.
Uses 8 explicit n-by-6 integer matrices for n=20,...,27, and one
28-by-6 repeated seed for n >= 28, with 28 quartic coefficient checks.
NO floating point, NumPy, optimization, or symbolic algebra needed.
"""
from pathlib import Path
from math import isqrt, comb
import json
ROOT=Path(__file__).resolve().parent.parent/'certificates'
T=10**10
A=1414213562374
B=10**12
assert A*A>2*B*B
L={20:6985,21:8116,22:9363,23:10732,24:12228,25:13857,26:15625,27:17537}

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def plus(x,y):return [a+b for a,b in zip(x,y)]
def minus(x,y):return [a-b for a,b in zip(x,y)]
def lowernorm(x):return isqrt(dot(x,x)*T*T)
def stats(X):
  n=len(X)
  assert n>0 and all(len(r)==6 and all(type(a)==int for a in r) for r in X)
  H=sum(dot(x,x) for x in X)
  Slb=sum(lowernorm(plus(X[i],X[j]))+lowernorm(minus(X[i],X[j])) for i in range(n) for j in range(i+1,n))
  return H,Slb

def polyadd(p,q):
 r=[0]*max(len(p),len(q))
 for i,v in enumerate(p):r[i]+=v
 for i,v in enumerate(q):r[i]+=v
 return r

def mul(p,q):
 r=[0]*(len(p)+len(q)-1)
 for i,a in enumerate(p):
  for j,b in enumerate(q):r[i+j]+=a*b
 return r

def shift1(p):return [sum(p[j]*comb(j,i) for j in range(i,len(p))) for i in range(len(p))]

def check_finite(n):
 X=json.loads((ROOT/f'finite_D{n}_k6.json').read_text())['rows']
 assert len(X)==n
 H,S=stats(X)
 # S^2/(2 H T^2) > one-bit optimal L
 P=S*S-2*L[n]*H*T*T
 assert P>0,(n,P)
 print(f'PASS finite D_{n}: 6D vector Bell score > exact one-bit L={L[n]}; integer difference positive')

def check_infinite():
 X=json.loads((ROOT/'seed_D28_k6.json').read_text())['rows']
 assert len(X)==28
 H0=sum(dot(x,x) for x in X)
 e=[lowernorm(x) for x in X]
 f={(i,j):lowernorm(plus(X[i],X[j]))+lowernorm(minus(X[i],X[j])) for i in range(28) for j in range(i+1,28)}
 A0=sum(e)+sum(f.values())
 for s in range(28):
  h=[int(i<s) for i in range(28)]
  Hs=sum(h[i]*dot(X[i],X[i]) for i in range(28))
  B0=sum((h[i]+h[j])*f[i,j] for i,j in f)+sum((2*h[i]-1)*e[i] for i in range(28))
  C0=sum(h[i]*h[j]*f[i,j] for i,j in f)
  S=[C0,B0,A0] # S(t) >= S_poly(t)/T for t copies + prefix length s
  H=[Hs,H0]
  n=[s,28]
  two_n_minus1=[2*s-1,56]
  n_minus1=[s-1,28]
  q=mul(mul(n,n_minus1),two_n_minus1)
  P=polyadd([3*B*v for v in mul(S,S)],[-2*A*T*T*v for v in mul(H,q)])
  assert len(P)==5
  coeff=shift1(P)
  assert all(v>0 for v in coeff),(s,[str(v)[:20] for v in coeff])
  print(f'PASS infinite remainder s={s:02d}: all 5 coefficients of P_s(1+u) positive')
 print('CERTIFIED: rank-6 real-vector Bell violation for ALL n >= 28')

if __name__=='__main__':
 for n in L:check_finite(n)
 check_infinite()
 print('THEOREM: for all n>=20, rank-six vector strategies exceed one-bit classical bound.\nClifford implementation: local complex quantum dimension <=8.')
