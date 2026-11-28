#!/usr/bin/env python3
"""Exact finite interval certificate: D11 correlation Schmidt-number <=3 <1088.
Uses strong-concavity + weighted Welch rank-5 frame-energy bound.
No floating arithmetic in the proof. Certifies lower correction > 27/100
on all possible length variances. Maintains exact Fraction endpoints.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
import json
n=11
TARGET=F(27,100)
VCUT=F(1,5)-F(1,n)
VMAX=F(n-1,n)
SCALE=1000000

def sqrt_up(x):
    x=F(x)
    if x==0: return F(0)
    t=x.numerator*SCALE*SCALE
    d=x.denominator
    q=isqrt(t//d)
    if q*q*d<t: q+=1
    assert q*q*d>=t
    return F(q,SCALE)

def lower(left,right):
    assert F(0)<=left<=right<=VMAX
    p_hi=F(1,n)+sqrt_up(F(n-1,n)*right)
    vpen=F(n-2,4)*left + max(F(0),VCUT-right)/2
    return vpen/(2*p_hi*sqrt_up(2*p_hi))

# All possible values v in [0,10/11].
# Each interval is independently certified by the lower bound at left/right.
# Rational dyadic bisection is only to find a short finite list of intervals.
accepted=[]
queue=[(F(0),VMAX,0)]
while queue:
    l,r,depth=queue.pop()
    value=lower(l,r)
    if value>TARGET:
        accepted.append((l,r,value))
    else:
        if depth>30: raise RuntimeError(f'Failed to certify interval {l}, {r}: {value}')
        mid=(l+r)/2
        queue.append((mid,r,depth+1))
        queue.append((l,mid,depth+1))
accepted.sort()
assert accepted[0][0]==0 and accepted[-1][1]==VMAX
assert all(accepted[i][1]==accepted[i+1][0] for i in range(len(accepted)-1))
assert all(value>TARGET for _,_,value in accepted)
# D11: Q=1100, L_onebit=1088. Need: sqrt(2200)-sqrt(2176) < 27/100.
# Exact: difference = 24/(sqrt(2200)+sqrt(2176)); both roots > 45,
# thus diff < 24/90=4/15 < 27/100.
assert 2200>45**2 and 2176>45**2 and F(4,15)<TARGET
# Hence vector-rank-5 <= (sqrt(2200)-TARGET)^2/2 < 1088.
spec=spec_from_file_location('dn',str(Path(__file__).resolve().parent/'deps'/'verify_dn.py'))
module=module_from_spec(spec);spec.loader.exec_module(module)
w=module.WITNESSES[11]
assert module.bell_score(w)==1088
# a=5,b=7 may or may not match; existing v1 verified exact via independent grid parameters
best=[]
for a in range(1,30):
 for b in range(1,45):
  bound,N,defect=module.cert_bound(11,a,b)
  if bound==1088:
   best.append((a,b))
assert best, 'No exact integer upper certificate found'
print('D11 verifier PASS')
print('Interval count',len(accepted),'max width',float(max(r-l for l,r,_ in accepted)))
print('Smallest certified correction',float(min(z for _,_,z in accepted)), '> 27/100')
print('Upper one-bit lattice certificates, first 5:',best[:5])
print('Theorem: Q_D11(Schmidt <= 3) <= (sqrt(2200) - 27/100)^2/2 < 1088 = L_1bit(D11)')
output=[dict(left=f'{l.numerator}/{l.denominator}',right=f'{r.numerator}/{r.denominator}',correction_lower=f'{z.numerator}/{z.denominator}') for l,r,z in accepted]
path=Path(__file__).resolve().parent/'D11_INTERVAL_CERTIFICATE.json'
path.write_text(json.dumps({'dimension':11,'target':'27/100','intervals':output},ensure_ascii=False,indent=2)+'\n')
print('Certificate saved',path)
