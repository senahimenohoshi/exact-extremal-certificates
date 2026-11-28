#!/usr/bin/env python3
"""Exact one-bit Bell bounds for type A_{n-1}, n=3,...,18.
Rational lattice certificates except n=9, which is exhaustively enumerated.
Only Python standard library; all arithmetic integers.
"""
from itertools import permutations

W={
3:(0,2,1),
4:(1,3,0,2),
5:(1,4,2,0,3),
6:(1,3,5,0,2,4),
7:(1,4,6,0,2,5,3),
8:(2,4,7,0,3,6,1,5),
9:(2,3,6,8,0,4,1,7,5),
10:(2,4,7,9,0,5,1,8,6,3),
11:(7,5,2,0,10,6,9,3,1,8,4),
12:(7,2,4,11,8,0,3,10,6,1,9,5),
13:(6,9,2,5,11,0,10,4,1,12,8,3,7),
14:(5,10,1,11,6,2,12,8,0,13,3,9,7,4),
15:(4,7,12,3,11,6,14,0,2,8,13,1,9,5,10),
16:(9,5,10,14,3,0,8,12,15,1,6,2,13,11,7,4),
17:(10,4,7,14,11,3,0,15,5,9,16,1,13,2,6,8,12),
18:(8,11,3,15,6,1,10,16,13,0,4,17,7,2,12,14,9,5),
}
C={3:(2,3),4:(1,1),5:(2,3),6:(2,3),7:(2,3),8:(2,3),10:(5,7),11:(2,3),12:(5,7),13:(12,17),14:(5,7),15:(5,7),16:(5,7),17:(12,17),18:(5,7)}

def score(w):
 n=len(w)
 return sum(max(j-i,abs(w[i]-w[j])) for i in range(n) for j in range(i+1,n))

def bound(n,a,b):
 H=n*(n*n-1)//3
 delta=sum(min((b*(2*j-n+1))%(2*a),(-b*(2*j-n+1))%(2*a))**2 for j in range(n))
 return ((2*a*a+b*b)*H-delta)//(4*a*b),delta

def run():
 for n,w in W.items():
  assert len(w)==n and sorted(w)==list(range(n))
  L=score(w)
  if n==9:
   max_all=max(score(p) for p in permutations(range(n)))
   assert max_all==L,(n,max_all,L)
   cert='full n! exhaustive enumeration'
  else:
   a,b=C[n]
   top,df=bound(n,a,b)
   assert top==L,(n,top,L)
   cert=f'grid ({a},{b}), delta={df}'
  Q4=n*n*(n-1)
  if n<=16:assert 4*L>=Q4
  if n>=17:assert 4*L<Q4
  print(f'A_{n-1:02d}: L={L:4d}, 4Q={Q4:5d}, certificate={cert}')
 print('PASS: A_{n-1} n=3..18, sharp quantum crossover n=17; n>=17 from Cauchy.')
if __name__=='__main__':run()
