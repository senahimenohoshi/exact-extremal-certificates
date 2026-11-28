#!/usr/bin/env python3
"""Analytic subproblem of V8's all-state trace-norm formula.
For fixed Hermitian matrices H_i, minimize
 J(p)=sum_{ab} G_ab/(sqrt(p_a*p_b)), G_ab=sum_i |(H_i)_ab|^2.
The positive p-simplex problem is convex. For diagonal G it is explicit.
"""
from fractions import Fraction as F
G=(F(16),F(9),F(4),F(1))
P=(F(4,10),F(3,10),F(2,10),F(1,10))
J=sum(x/p for x,p in zip(G,P))
Juniform=sum(x/F(1,4) for x in G)
assert sum(P)==1
assert J==100 and Juniform==120
assert all(x/p**2==100 for x,p in zip(G,P))  # KKT for diagonal G
print('PASS diagonal 4x4 fixed-matrix Schmidt optimization: J_opt=100, J_uniform=120')
print('For fixed H, numerator identical; optimizing Schmidt weights gives 20% quotient gain.')
