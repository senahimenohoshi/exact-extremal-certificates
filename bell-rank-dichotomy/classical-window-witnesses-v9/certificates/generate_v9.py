#!/usr/bin/env python3
"""Optional witness generation: inflate 13 known signed-permutation seeds.

Requires numpy for efficient exploration. NOT required by verify_v9.py.
All output is rechecked using the strict stdlib integer verifier.
"""
import json
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
full=json.loads((ROOT/'classical_D20_D189.json').read_text())
seeds={n:full[str(n)]['strategy'] for n in range(20,33)}

def inflate(seed,n,mode):
    b=len(seed);m,s=divmod(n,b)
    if mode=='first': slots=list(range(s))
    elif mode=='last': slots=list(range(b-s,b))
    elif mode=='large': slots=sorted(range(b),key=lambda k:abs(seed[k]),reverse=True)[:s]
    elif mode=='middle': slots=sorted(range(b),key=lambda k:abs(seed[k]-b//2))[:s]
    count=np.full(b,m,dtype=np.int64)
    count[slots]+=1
    starts=np.zeros(b,dtype=np.int64)
    p=0
    for k in sorted(range(b),key=lambda k:abs(seed[k])):
        starts[k]=p;p+=int(count[k])
    t=[]
    for k in range(b):
        t.extend((1 if seed[k]>=0 else -1)*a for a in range(int(starts[k]),int(starts[k]+count[k])))
    return np.array(t,dtype=np.int64)

def score(t):
    n=len(t);i,j=np.triu_indices(n,1)
    return int((np.maximum(i+j,abs(t[i]+t[j]))+np.maximum(j-i,abs(t[i]-t[j]))).sum())

if __name__=='__main__':
    result={}
    for n in range(20,190):
        if n<=32:
            t=np.asarray(seeds[n],dtype=np.int64)
            sc=score(t)
            result[n]=(sc,'original')
        else:
            best=(-1,None)
            for b,seed in seeds.items():
                for mode in ('first','last','large','middle'):
                    t=inflate(seed,n,mode)
                    z=score(t)
                    if z>best[0]:best=(z,f'{b}/{mode}')
            result[n]=best
        sc,source=result[n]
        assert 2450*sc>n*(48*n-35)**2, (n,sc,source)
    print('PASS all 170 n: optional inflation reproduces finite strict margins')
    print('n=20',result[20], 'n=189',result[189])
