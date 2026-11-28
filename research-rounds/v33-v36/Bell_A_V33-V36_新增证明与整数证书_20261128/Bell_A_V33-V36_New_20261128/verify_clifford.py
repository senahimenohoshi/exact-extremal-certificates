#!/usr/bin/env python3
"""Exact algebra check: k=6,7 Clifford in complex d8, k=8,9 in d16."""
from itertools import product
import sympy as s
I=s.eye(2);X=s.Matrix([[0,1],[1,0]]);Y=s.Matrix([[0,-s.I],[s.I,0]]);Z=s.diag(1,-1)
Pauli={'I':I,'X':X,'Y':Y,'Z':Z}
def tensor(word):
 a=s.ones(1,1)
 for w in word:a=s.kronecker_product(a,Pauli[w])
 return a
for q in [3,4]:
 d=2**q
 gamma=[tensor('Z'*j+c+'I'*(q-j-1)) for j in range(q) for c in 'XY']+[tensor('Z'*q)]
 for i,A in enumerate(gamma):
  assert A.H==A and A*A==s.eye(d)
  for j in range(i):assert A*gamma[j]+gamma[j]*A == s.zeros(d)
 for j,A in enumerate(gamma):
  for k,B in enumerate(gamma):
   assert s.trace(A*B)==(d if j==k else 0)
 print(f'Clifford {len(gamma)} generators in complex dimension {d}: exact PASS')
