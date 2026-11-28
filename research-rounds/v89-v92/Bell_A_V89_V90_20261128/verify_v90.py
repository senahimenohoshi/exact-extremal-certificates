#!/usr/bin/env python3
"""Reproducible V90 symbolic phase-bound checks plus non-orthogonal subspace spot checks."""
import sympy as S
import numpy as np
import math
rt=S.sqrt(2)
a=rt/8;b=5*rt/128;H=107*rt/128-1
D,ell,t=S.symbols('D ell t',positive=True)
# The general kernel: a>0,b>0,s positive integer; expansion via t=1/D
ag,bg,L,p1,p2=S.symbols('ag bg L p1 p2',positive=True)
# fixed s=2 and arbitrary dimension overlap ell; linear proportions
for proportions in [(S.Rational(1,2),S.Rational(1,2)),(S.Rational(1,3),S.Rational(2,3))]:
  d1=proportions[0]*(D+ell)
  d2=proportions[1]*(D+ell)
  C=lambda x: ag/x+3*bg/(x*(x+2))
  harmonic=S.cancel(1/(1/C(d1)+1/C(d2)))
  # recover first two coefficients in 1/D expansion, independent of split
  coeff=S.series(harmonic.subs(D,1/t),t,0,3).removeO().expand()
  expected=ag*t+(6*bg-ag*ell)*t*t
  assert S.simplify(coeff-expected)==0
  print('two-block asymptotic works for proportions',proportions)
# closed form phase constant for original kernel
for s,L in [(1,0),(2,0),(3,0),(3,1),(4,0),(4,1),(4,2)]:
  coeff=S.simplify((a*(1+L)-3*(s-1)*b)/(rt/128))
  assert S.simplify(coeff-(16*(1+L)-15*(s-1)))==0
  print('blocks=',s,'overlap=',L,'scaled coefficient=',coeff)
assert S.simplify(H/(a-3*b)-(107-64*rt))==0

# The upper bound is valid even when the subspaces are NOT orthogonal.
rng=np.random.default_rng(882011)
f=lambda z: np.sqrt(1+np.sqrt(np.maximum(0,1-z)))
for d, dims in [(12,[6,6]),(15,[5,5,5]),(17,[6,6,6])]:
    rows=[]; weights=[]
    for di in dims:
      # random column-orthogonal subspace, independent across blocks, not orthogonal across blocks
      Q,_=np.linalg.qr(rng.normal(size=(d,di)))
      Y=rng.normal(size=(45,di));Y/=np.linalg.norm(Y,axis=1,keepdims=True)
      rows.append(Y@Q.T)
      weights.extend([1/(45*len(dims))]*45)
    X=np.concatenate(rows)
    p=np.array(weights)
    E=float(p @ f(np.clip((X @ X.T)**2,0,1)) @ p)
    A=float(a);B=float(b); hh=float(H)
    c=lambda j:A/j+3*B/(j*(j+2))
    upper=math.sqrt(2)-1/sum(1/c(j) for j in dims)-hh/len(p)
    print('nonorthogonal test',d,dims,'actual E',round(E,12),'universal upper',round(upper,12),'slack',round(upper-E,12))
    assert E<=upper+1e-12
print('V90 symbolic asymptotics and nonorthogonal sample tests PASS')
