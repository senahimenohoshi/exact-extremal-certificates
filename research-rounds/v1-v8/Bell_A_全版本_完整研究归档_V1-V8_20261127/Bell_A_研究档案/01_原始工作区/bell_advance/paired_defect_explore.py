from scipy.optimize import linear_sum_assignment
from math import gcd
import numpy as np
from heapq import heappush,heappop

def cost(n,a,b):
    z=np.arange(n,dtype=np.int64)*b
    er=np.mod(z,2*a)
    de=np.minimum(er,2*a-er)**2
    od=np.minimum(np.abs(er-a),2*a-np.abs(er-a))**2
    return np.minimum(de[:,None]+de[None,:],od[:,None]+od[None,:])

def bound(n,a,b):
    C=cost(n,a,b)
    ix,iy=linear_sum_assignment(C)
    delta=int(C[ix,iy].sum())
    N=n*(n-1)*(2*n-1)//6
    return ((4*a*a+2*b*b)*N-delta)//(2*a*b),delta,list(iy)

for n in [7,10,17,18,19,20,21,22,23,24,25,26,27,28,29,30]:
    bs=[]
    for a in range(1,71):
        for b in range(a,2*a+1):
            if gcd(a,b)>1:continue
            upper,delta,p=bound(n,a,b)
            bs.append((upper,a,b,delta))
    bs.sort()
    print(n, bs[:6], flush=True)
