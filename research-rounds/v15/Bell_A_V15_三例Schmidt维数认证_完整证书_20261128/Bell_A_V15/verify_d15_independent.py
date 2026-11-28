#!/usr/bin/env python3
"""Independent coverage audit of the archived D15 rational rectangle list.
This never calls the interval-generating algorithm. All endpoints and bounds
are rationals; the y-coverage is rechecked slab by slab.
"""
import json
from fractions import Fraction as F
from pathlib import Path
from verify_d15 import rectangle_deficit_lower, j_lower, GOAL
P=Path(__file__).with_name('V15_D15_RECTANGLE_CERTIFICATE.json')
data=json.loads(P.read_text())
R=[tuple(map(F,row)) for row in data['accepted_rectangles']]
assert len(R)==1707
xcoords=sorted(set([F(0),F(1,50)]+[x for r in R for x in (r[0],r[1])]))
assert xcoords[0]==0 and xcoords[-1]==F(1,50)
for a,b,c,d in R:
    assert 0<=a<b<=F(1,50) and F(1,5)<=c<d<=1
    assert rectangle_deficit_lower(a,b,c,d)>GOAL
for xl,xr in zip(xcoords,xcoords[1:]):
    mid=(xl+xr)/2
    y=sorted([(c,d) for a,b,c,d in R if a<mid<b])
    assert y and y[0][0]==F(1,5) and y[-1][1]==1
    assert all(y1==y2 for (x1,y1),(y2,z2) in zip(y,y[1:])),(xl,xr)
assert j_lower(F(1,50),F(1,50))>GOAL
print('PASS independent D15: all 1707 rectangles, all 61 rational x-slabs, no gaps or overlaps')
