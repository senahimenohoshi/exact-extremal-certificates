#!/usr/bin/env python3
"""V18 SELF-CONTAINED CERTIFICATE VERIFIER (no solver, no imports outside stdlib).

Inputs: static witnessed permutations A_17_to_344_witnesses.json and
B_10_to_165_witnesses.json, plus general analytic theorems recorded in PROOF_V18.md.
The code *verifies* finite witnesses and exact Pell-rational infinite-tail
positivity certificates. It does not itself prove the analytic sphere potential
inequality or original V3 sphere-rank 1-bit lower bound.
"""
from fractions import Fraction as F
from pathlib import Path
import json,math
ROOT=Path(__file__).resolve().parent
E=F(48,35)
C_A=F(16,27)
C_B=F(4,27)
RT_LO=F(1607521,1136689)
assert RT_LO*RT_LO < 2

def sign2(a,b):
    """Exact sign(a+b*sqrt2) for rational a,b."""
    if not isinstance(a,F): a=F(a)
    if not isinstance(b,F): b=F(b)
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if a>0 and b>0:return 1
    if a<0 and b<0:return -1
    d=a*a-2*b*b
    if a>0:return (d>0)-(d<0)
    return (d<0)-(d>0)

def add(x,y):return x[0]+y[0],x[1]+y[1]
def minus(x,y):return x[0]-y[0],x[1]-y[1]
def abs2(x):return x if sign2(*x)>=0 else (-x[0],-x[1])
def max2(x,y):return x if sign2(*minus(x,y))>=0 else y

def a_witness(p):
 n=len(p); assert sorted(p)==list(range(n))
 return sum(max(j-i,abs(p[i]-p[j])) for i in range(n) for j in range(i+1,n))

def a_rank5_upper(n):
 return F(n**3,8)*(E-C_A/F(n*n))**2

def b_witness(t):
 n=len(t); assert sorted(map(abs,t))==list(range(n))
 s=[(1,i) for i in range(n)]
 p=[(1 if i>=0 else -1,(1 if i>=0 else -1)*abs(i)) for i in t]
 x=F(0);y=F(0)
 for i in range(n):x+=1;y+=max(i,abs(t[i]))
 for i in range(n):
  for j in range(i+1,n):
   v=max2(add(s[i],s[j]),abs2(add(p[i],p[j])))
   w=max2(minus(s[j],s[i]),abs2(minus(p[j],p[i])))
   z=add(v,w)
   x+=z[1];y+=F(z[0],2)
 return x,y

def b_rank5_upper(n):
 """Returns exact algebraic pair (rational_a,rational_b) for U_B(n)."""
 n=F(n)
 return (E*E/2*n**3-E*n*n+(F(3,2)-C_B*E)*n+C_B+C_B*C_B/(2*n),E*n*n-n-C_B)

def a_tail_over_n(n,rt=RT_LO):
 n=F(n)
 return (rt/6-F(288,1225))*n*n+(1-rt)*n/2+rt/3-F(1,2)+F(64,315)-F(32,729)/n**2

def a_tail_prime(n,rt=RT_LO):
 n=F(n)
 return 2*(rt/6-F(288,1225))*n+(1-rt)/2+F(64,729)/n**3

def a_tail_second(n,rt=RT_LO):
 n=F(n)
 return 2*(rt/6-F(288,1225))-F(192,729)/n**4

def b_tail_coeff(rt=RT_LO):
 return 2*rt/3-F(1152,1225), F(153,35)-F(118,35)*rt,F(-2077,630)+F(7,3)*rt, F(4,27)*(rt-1)

def b_tail(n,rt=RT_LO):
 n=F(n); a,b,c,d=b_tail_coeff(rt)
 return a*n**3+b*n*n+c*n+d-F(8,729)/n

def b_tail_prime(n,rt=RT_LO):
 n=F(n); a,b,c,d=b_tail_coeff(rt)
 return 3*a*n*n+2*b*n+c+F(8,729)/n**2

def b_tail_second(n,rt=RT_LO):
 n=F(n); a,b,c,d=b_tail_coeff(rt)
 return 6*a*n+2*b-F(16,729)/n**3

def b_tail_third(n,rt=RT_LO):
 n=F(n); a,b,c,d=b_tail_coeff(rt)
 return 6*a+F(48,729)/n**4

def validate():
 A=json.loads((ROOT/'A_17_to_344_witnesses.json').read_text())
 B=json.loads((ROOT/'B_10_to_165_witnesses.json').read_text())
 assert set(map(int,A))==set(range(17,345))
 assert set(map(int,B))==set(range(10,166))
 minA=(None,None);minB=(None,None)
 for n in range(17,345):
  W=a_witness(A[str(n)]);margin=F(W)-a_rank5_upper(n)
  assert margin>0,(n,W)
  if minA[1] is None or margin<minA[1]:minA=(n,margin)
 for n in range(10,166):
  W=b_witness(B[str(n)]);D=minus(W,b_rank5_upper(n))
  assert sign2(*D)>0,(n,D)
  val=float(D[0])+math.sqrt(2)*float(D[1])
  if minB[1] is None or val<minB[1]:minB=(n,val)
 # Tail: a_gap_over_n at 345, derivative and second derivative strictly positive.
 # For x>0, a_gap_over_n'''=768/(729*x^5)>0. Thus positivity for all x>=345.
 assert a_tail_over_n(345)>0 and a_tail_prime(345)>0 and a_tail_second(345)>0
 assert a_tail_over_n(344)<0 # only a comparison threshold, not a physical no-go
 # sqrt2 coefficient in exact (not rational-approximated) a_gap_over_n is
 # (n-1)(n-2)/6 >=0, and same is true of derivatives for n>=345.
 assert b_tail(166)>0 and b_tail_prime(166)>0 and b_tail_second(166)>0
 assert b_tail_coeff()[0]>0 # b_tail'''=6*a+48/(729*x^4)>0 all x>0
 assert b_tail(165)<0 # only a comparison threshold
 # sqrt2 coefficient in b_tail = (2/3)n^3 -(118/35)n^2 +(7/3)n+4/27
 # and its first two derivatives are positive for every n>=166.
 for n in (166,200,345):
  assert F(2,3)*n**3-F(118,35)*n*n+F(7,3)*n+F(4,27)>0
  assert 2*n*n-F(236,35)*n+F(7,3)>0
  assert 4*n-F(236,35)>0
 print('PASS A: 328 integer witnesses, n=17..344; minimum certified gap:',minA[0],float(minA[1]))
 print('PASS A: all n>=345 via exact rational polynomial + derivative certificate')
 print('PASS B: 156 Q(sqrt2) witnesses, n=10..165; minimum gap:',minB)
 print('PASS B: all n>=166 via exact rational polynomial + derivative certificate')
 print('PROVED conditional on documented analytic lemmas: V_5(A)<L_1bit(A) n>=17; V_5(B)<L_1bit(B) n>=10')

if __name__=='__main__':validate()
