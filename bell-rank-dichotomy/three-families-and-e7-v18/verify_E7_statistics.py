#!/usr/bin/env python3
"""E7 sparse binary XOR game statistics from its exact integer Gram matrix.
Decimal used only for statistical sample-size display, not proof of Bell bounds.
"""
from itertools import combinations
from collections import Counter
from decimal import Decimal as D, getcontext, ROUND_CEILING
from math import ceil
getcontext().prec=65
R=[]
for i,j in combinations(range(8),2):R.append(tuple(2*(int(k==j)-int(k==i)) for k in range(8)))
for trip in combinations(range(7),3):
 p=set(trip)|{7};R.append(tuple(1 if k in p else -1 for k in range(8)))
counts=Counter(sum(x*y for x,y in zip(a,b)) for a in R for b in R)
assert counts==Counter({0:1890,4:1344,-4:672,8:63})
K=sum(abs(k)*c for k,c in counts.items())//8
Q=sum(k*k*c for k,c in counts.items())//64
assert K==1071 and Q==567

def report(name,K,Q,L,U):
 for label,threshold in [('one-bit',L),('SN<=3',U)]:
  gap=(D(Q)-threshold)/(D(2)*D(K))
  required=(D(20).ln()/(D(2)*gap*gap)).to_integral_value(rounding=ROUND_CEILING)
  print(name,label,'threshold=',format(threshold,'.12f'),'visibility=',format(threshold/D(Q),'.9%'),'Hoeffding-N=',required)

U7=(D(567).sqrt()-D(1)/D(5))**2
U10=(D(1620).sqrt()-D(1)/D(8))**2/D(2)
report('E7/63',K,Q,D(563),U7)
report('D10/90',1530,810,D(805),U10)
print('PASS E7 Gram: total nonzero ordered positions',sum(c for a,c in counts.items() if a),'/',len(R)**2, 'total coefficient L1',K,'squared sum',Q)
