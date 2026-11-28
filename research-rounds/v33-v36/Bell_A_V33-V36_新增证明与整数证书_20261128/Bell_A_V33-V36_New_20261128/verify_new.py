#!/usr/bin/env python3
"""Independent integer verifier for 10 new rank-limited D_n Bell witnesses.
No numeric optimizer, numpy or floating-point arithmetic required.
The rational-grid classical upper bound is the V3/V4 prior analytic lemma.
"""
import json, math
from pathlib import Path
DIR=Path(__file__).resolve().parent

def classical_score(t):
 n=len(t)
 return sum(max(i+j,abs(t[i]+t[j]))+max(j-i,abs(t[i]-t[j]))
            for i in range(n) for j in range(i+1,n))

def rational_classical_upper(n,a=12,b=17):
 N=n*(n-1)*(2*n-1)//6
 defect=sum(min((b*j)%a,(-b*j)%a)**2 for j in range(n))
 return ((2*a*a+b*b)*N-defect)//(a*b)

def quantum_witness_exact(rows,T,L):
 n=len(rows); k=len(rows[0]); assert all(len(x)==k for x in rows)
 H=sum(x*x for row in rows for x in row)
 S=sum(math.isqrt(sum((rows[i][a]+sign*rows[j][a])**2 for a in range(k))*T*T)
       for i in range(n) for j in range(i+1,n) for sign in (1,-1))
 delta=S*S - 2*H*T*T*L
 return H,S,delta

def main():
 data=json.loads((DIR/'FINITERANK_WITNESSES_10_19.json').read_text())
 cls=json.loads((DIR/'CLASSICAL_DEPENDENCY_10_19.json').read_text())
 assert set(map(int,data))==set(range(10,20))==set(map(int,cls))
 for n in range(10,20):
  x=data[str(n)]; w=cls[str(n)]; t=w['signed_permutation']
  assert sorted(map(abs,t))==list(range(n))
  L=rational_classical_upper(n)
  assert classical_score(t)==L==w['exact_classical']==x['classical_one_bit_exact']
  assert x['n']==n
  k=x['rank'];T=x['sqrt_floor_T']; H,S,delta=quantum_witness_exact(x['rows'],T,L)
  assert delta>0
  assert str(delta)==x['strict_integer_gap']
  assert k == (9 if n==10 else 8 if n<=12 else 7)
  print(f'D{n:02d} rank{k}  classical={L}  strict_margin_numerator_digits={len(str(delta))} PASS')
 print('ALL TEN FINITE EXACT INTEGER CERTIFICATES PASS')

if __name__=='__main__':main()
