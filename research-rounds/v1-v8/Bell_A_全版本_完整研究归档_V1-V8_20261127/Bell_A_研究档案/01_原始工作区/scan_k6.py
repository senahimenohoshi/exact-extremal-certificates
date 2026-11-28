import sys, math
sys.path.insert(0,'/mnt/data')
from rank_scan import optimize,L
for n in [13,14,16,18,20,22,24,26,28,30,32,36,40,48,54]:
    z,B=optimize(n,6,restarts=70 if n<=24 else 30,steps=170,seed=66)
    up=math.sqrt(2)/3*n*(n-1)*(2*n-1)
    print(f'n={n} rank6={z:.6f} > L={L.get(n)} up={up:.4f} diffup={z-up:.4f}',flush=True)
    if z>up: 
       import numpy as np
       np.savez(f'/mnt/data/rank6_n{n}.npz',B=B,score=z)
