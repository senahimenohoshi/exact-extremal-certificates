#!/usr/bin/env python3
"""Exact standard-library certificate: N_min(3)=7 for the V67 energy kernel.
No floating-point decisions.
"""
from fractions import Fraction as Q
from math import isqrt

def sq_low(x, scale=10**12):
    assert x >= 0
    z = Q(isqrt(x.numerator*scale*scale//x.denominator),scale)
    assert z*z<=x
    return z

def sq_up(x,scale=10**12):
    lo=sq_low(x,scale)
    return lo if lo*lo==x else lo+Q(1,scale)

def K_low(z):
    return sq_low(1+sq_low(1-z*z))

# u1,e1, u2,e2, u3,e3, and four tetrahedral sign vectors.
signs=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
vecs=[(19,0,0,0),(0,19,0,0),(0,0,19,0)] + [tuple(8*s for s in row)+(13,) for row in signs]
assert len(vecs)==7
assert all(sum(x*x for x in v)==361 for v in vecs)
ordered=[]
for u in vecs:
 for v in vecs:
  dot=Q(sum(x*y for x,y in zip(u,v)),361)
  ordered.append(K_low(dot))
E_low=sum(ordered,Q(0))/49
assert E_low>Q(4,3)
# 3 axis-axis unordered, 12 axis-tetra unordered, 6 tetra-tetra unordered.
from collections import Counter
cnt=Counter(abs(Q(sum(x*y for x,y in zip(vecs[i],vecs[j])),361)) for i in range(7) for j in range(i+1,7))
assert cnt=={Q(0):3,Q(8,19):12,Q(105,361):6},cnt

# For N<=5, E_N <= (1+(N-1)*sqrt2)/N <= (1+4sqrt2)/5 <4/3,
# since sqrt2 <17/12 (check exactly).
assert Q(2)<Q(17,12)**2
assert (Q(1)+4*Q(17,12))/5==Q(4,3)
# For N=6, Welch/Jensen gives E6 <=1/6+5/6 * K(sqrt(1/10)).
# This is <4/3 since sqrt(9/10)<24/25, K(...)<7/5.
assert Q(9,10)<Q(24,25)**2
assert 1+Q(24,25)==Q(7,5)**2
assert (Q(1)+5*Q(7,5))/6==Q(4,3)

print('V70 EXACT CERTIFICATE PASSED')
print('7 vectors (integer coordinates):')
for v in vecs: print(v)
print('inner-product class multiplicities:',{str(k):v for k,v in cnt.items()})
print('strict 7-point rational lower bound: ',str(E_low))
print('E7 greater than 4/3 by at least',str(E_low-Q(4,3)))
print('numerical lower energy',float(E_low),'gap',float(E_low-Q(4,3)))
print('N<=5 and N=6 analytic strict exclusions PASSED')
