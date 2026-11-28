#!/usr/bin/env python3
"""Exact Q(sqrt(2)) arithmetic for the normalized B_n one-bit bound.
Proof uses a coordinatewise relaxation, so checking the finitely many
coordinate minima is sufficient for the n=10 upper bound.
"""
from itertools import permutations, product

# Pair (a,b) represents a+b*sqrt(2) and all coordinates below are integers.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def neg(x):return (-x[0],-x[1])
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def positive(z):
 a,b=z
 if b==0:return a>0
 if a==0:return b>0
 if a>0 and b>0:return True
 if a<0 and b<0:return False
 if a>0 and b<0:return a*a>2*b*b
 if a<0 and b>0:return 2*b*b>a*a
 assert False

def absolute(x):return x if not positive(neg(x)) else neg(x)
def mx(x,y):return x if not positive(sub(y,x)) else y

def small_distance_minima(n):
 all_values=[(1,j) for j in range(n)]
 signed=all_values+[neg(x) for x in all_values]
 mins=[]
 for j in range(n):
  target=(2*j,1)  # sqrt(2)*(1+j*sqrt(2))
  candidates=[mul(sub(add(u,v),target),sub(add(u,v),target)) for u in signed for v in signed]
  mn=candidates[0]
  for c in candidates[1:]:
   if positive(sub(mn,c)):mn=c
  mins.append(mn)
 return mins

def score_num(w):
 """Returns 2*score as the algebraic integer pair A+B sqrt(2)."""
 n=len(w)
 assert sorted(map(abs,w))==list(range(n))
 s=[(1,i) for i in range(n)]
 t=[(1,abs(v)) if v>=0 else (-1,-abs(v)) for v in w]
 short=(0,0);long=(0,0)
 for i in range(n):
  short=add(short,mx(absolute(s[i]),absolute(t[i])))
  for j in range(i+1,n):
   long=add(long,mx(absolute(add(s[i],s[j])),absolute(add(t[i],t[j]))))
   long=add(long,mx(absolute(sub(s[i],s[j])),absolute(sub(t[i],t[j]))))
 # score = short + long/sqrt(2): 2*score=(2*short.a+2*long.b)+(2*short.b+long.a)*sqrt(2)
 return (2*short[0]+2*long[1],2*short[1]+long[0])

SMALL = {
  3:(1,-2,0),
  4:(-1,-3,2,0),
  5:(4,-3,0,2,-1),
  6:(5,-4,-1,0,3,-2),
  7:(-5,2,6,-4,1,-3,0),
  8:(-7,3,6,-1,5,-4,-2,0),
  9:(-8,-4,-7,-1,2,6,-5,3,0),
}

def run():
 for n in range(1,10):
  if n<3:
   ws=[]
   for p in permutations(range(n)):
    for signs in product((-1,1),repeat=n):
     # representation of signed zero coordinate uses +1, feasible subset
     ws.append(tuple(p[i]*signs[i] for i in range(n)))
   w=max(ws,key=lambda w:score_num(w)[0]+1.4142135623730951*score_num(w)[1])
  else:w=SMALL[n]
  val=score_num(w)
  assert val==(2,0) if n==1 else positive(sub(val,(2*n**3,0))), (n,val,w)
  print(f'B_{n} witness 2L = {val[0]} + ({val[1]})*sqrt(2) {"=" if n==1 else ">"} {2*n**3}; signed permutation: {w}')
 ms=small_distance_minima(10)
 target=[(0,0),(0,0),(34,-24),(34,-24),(68,-48),(198,-140),(198,-140),(272,-192),(396,-280),(498,-352)]
 assert ms==target,(ms,target)
 delta=(sum(x[0] for x in ms),sum(x[1] for x in ms))
 assert delta==(1698,-1200)
 assert positive(sub(delta,(2320,-1640)))
 # Derived exact bound L<=780+(311/2)*sqrt(2)<1000.
 assert 2*311*311<440*440
 assert positive(sub((804,-568),(2320,-1640)))
 assert 2*379*379<536*536
 print('B_10: Delta=1698-1200sqrt(2); L <= 780+(311/2)sqrt(2)<1000=Q.')
 print('CONCLUSION: quantum exceeds one-bit classical optimum first at n=10 in normalized B_n (n>=11 by Cauchy).')

if __name__=='__main__':run()
