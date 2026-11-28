#!/usr/bin/env python3
"""Exact rational certificate for the D10 / FR10 real-rank-five upper bound.
Proof inputs: elementary Taylor bound, Welch frame bound, and six variance
intervals. Floating-point output is for display only, not for certification.
"""
from fractions import Fraction as F
from pathlib import Path
from math import sqrt
from importlib.util import spec_from_file_location, module_from_spec

# v=sum_i(p_i-1/10)^2, p_i=||b_i||^2/H. 0<=v<=9/10.
# If v>=1/16, Jensen deficit 2v>=1/8.
# Otherwise pmax <= 1/10 +sqrt((9/10)*v).
# On each interval [left,right] use rational pmax_ub and sqrt(2*pmax_ub)<sqrt_ub.
# Then the Welch penalty is bounded below by (1/10-right)/(4*pmax_ub*sqrt_ub).
INTERVALS=[
 (F(0), F(1,100), F(195,1000), F(625,1000)),
 (F(1,100), F(1,50), F(235,1000), F(686,1000)),
 (F(1,50), F(3,100), F(265,1000), F(729,1000)),
 (F(3,100), F(1,25), F(290,1000), F(762,1000)),
 (F(1,25), F(1,20), F(313,1000), F(792,1000)),
 (F(1,20), F(1,16), F(338,1000), F(823,1000)),
]
assert INTERVALS[0][0]==0 and INTERVALS[-1][1]==F(1,16)
assert all(INTERVALS[i][1]==INTERVALS[i+1][0] for i in range(len(INTERVALS)-1))
for i,(left,right,pub,rootub) in enumerate(INTERVALS):
 assert left<right<=F(1,16)
 assert (pub-F(1,10))**2 > F(9,10)*right
 assert pub>F(1,10)
 assert rootub**2>2*pub
 assert F(1,10)-right>0
 penalty=(F(1,10)-right)/(4*pub*rootub)
 corrected=2*left+penalty
 assert corrected>F(1,8),(i,corrected)
 print(f'PASS interval {i+1}: v in [{left},{right}], correction >= {corrected}, which exceeds 1/8')
# If v>=1/16, 2v>=1/8. Hence universally S/sqrt(H)<=sqrt(1620)-1/8.
# sqrt(1620)-sqrt(1610) =10/(sqrt(1620)+sqrt(1610))<1/8
# because sqrt(1620)>40 and sqrt(1610)>40.
assert 1620>40**2 and 1610>40**2
print('PASS all v: S(b)/sqrt(H) <= sqrt(1620)-1/8 < sqrt(1610)')
print('PROVED: real vector rank <=5 has D10 Bell value strictly less than 805')
# Independently validate exact one-bit bound, with explicit upper and lower integer certificate.
spec=spec_from_file_location('dn',str(Path(__file__).resolve().parent/'deps'/'verify_dn.py'))
module=module_from_spec(spec);spec.loader.exec_module(module)
w=module.WITNESSES[10]
assert module.bell_score(w)==805
bound,N,defect=module.cert_bound(10,5,7)
assert (bound,N,defect)==(805,285,20)
print('PASS L_1bit(D10)=805: signed-permutation witness + rational grid upper certificate')
print('Numerical reporting only: rank-five upper <=', (sqrt(1620)-1/8)**2/2)
print('Q(D10)=810 and visibility threshold is 805/810=',805/810)
