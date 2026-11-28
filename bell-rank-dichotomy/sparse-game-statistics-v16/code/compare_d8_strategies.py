#!/usr/bin/env python3
"""Conservative sufficient sampling bounds for TWO local-d=8 constructions.
Uses lower-rounded certified Bell scores from V6 and V11. At their stated
visibility, compare to the exact D20 one-bit classical bound 6985.
"""
import math
import csv
from pathlib import Path
n=20;W=n*(n-1)*(2*n-3);L=6985
ROWS=[
 ('V11 minimal real rank 6, local d=8',6989.7388395,0.99933),
 ('V6 real rank 7, local d=8',7037.1673302890,0.9975),
 ('Unrestricted root-direction, local d>=1024',7220.0,0.99933)
]
P=Path(__file__).resolve().parent.parent/'data'/'D20_resource_comparison.csv'
with P.open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['construction','local_d','certified_B_lower','visibility','margin_lower','hoeffding_at_observed_mean_alpha_05','conservative_alpha_beta_05'])
 for name,b,eta in ROWS:
  gap=eta*b-L
  assert gap>0
  count=math.ceil(2*W*W*math.log(20)/gap**2)
  power=math.ceil(8*W*W*math.log(20)/gap**2)
  w.writerow([name,8 if 'd=8' in name else 1024,b,eta,gap,count,power])
  print(f'{name}: gap≥{gap:.9f}; Hoeffding_at_mean≤{count:,} sufficient rounds; 95%-power bound≤{power:,} sufficient rounds')
