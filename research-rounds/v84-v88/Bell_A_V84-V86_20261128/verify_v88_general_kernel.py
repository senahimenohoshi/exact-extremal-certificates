#!/usr/bin/env python3
"""Pure rational verification of the universal kernel loss identity V88."""
from fractions import Fraction as Q
from itertools import product

# Unit vectors (3D), nonuniform rational weights, polynomial kernel.
v=[(Q(1),Q(0),Q(0)),(Q(0),Q(1),Q(0)),(Q(0),Q(0),Q(1)),(Q(3,5),Q(4,5),Q(0))]
p=[Q(1,10),Q(2,10),Q(3,10),Q(4,10)]
d=len(v[0]); n=len(v)
a,b,h=Q(1,8),Q(1,16),Q(1,2)
F=lambda z:Q(2)-a*z-b*z*z-h*z**3
z=[[sum(v[i][t]*v[j][t] for t in range(d))**2 for j in range(n)]for i in range(n)]
M1=sum(p[i]*p[j]*z[i][j] for i in range(n)for j in range(n))
M2=sum(p[i]*p[j]*z[i][j]**2 for i in range(n)for j in range(n))
E=sum(p[i]*p[j]*F(z[i][j]) for i in range(n)for j in range(n))
R=sum(p[i]*p[j]*h*z[i][j]**3 for i in range(n)for j in range(n)if i!=j)
Bd=Q(2)-a/Q(d)-b*Q(3,d*(d+2))
loss=a*(M1-Q(1,d))+b*(M2-Q(3,d*(d+2)))+h*sum(x*x for x in p)+R
assert Bd-E==loss
# The weighted uniformity deficit is exact, not approximate.
assert sum(x*x for x in p)-Q(1,n)==sum((x-Q(1,n))**2 for x in p)
print('V88 exact universal kernel loss budget checked with rational 3D vectors and nonuniform weights')
print('exact loss =',loss,'=',Bd-E)
