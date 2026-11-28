#!/usr/bin/env python3
"""Search for signed-permutation lower bounds L_1bit(D_n) exceeding the proven k<=5 upper n/2*(48n/35-1)^2.
EXPLORATORY search only. Final archived vectors are independently checked with exact integers.
"""
import random,math,json,sys
from pathlib import Path
P=Path(__file__).resolve().parent

def candidate(n, seed):
    rng=random.Random(seed)
    pts=[]
    for _ in range(n):
        a,b,c=(rng.gauss(0,1) for _ in range(3))
        norm=math.hypot(a,b,c)
        pts.append((a/norm,b/norm))
    s=[0]*n;t=[0]*n
    for k,i in enumerate(sorted(range(n),key=lambda i:abs(pts[i][0]))):s[i]=k if pts[i][0]>0 else -k
    for k,i in enumerate(sorted(range(n),key=lambda i:abs(pts[i][1]))):t[i]=k if pts[i][1]>0 else -k
    return s,t

def score(s,t):
    ap=sorted(abs(x+y) for x,y in zip(s,t))
    am=sorted(abs(x-y) for x,y in zip(s,t))
    return sum(i*(ap[i]+am[i]) for i in range(len(s)))

def gap(n,score):return 2450*score-n*(48*n-35)**2

def exact_verify(s,t):
    n=len(s)
    assert sorted(map(abs,s))==list(range(n))
    assert sorted(map(abs,t))==list(range(n))
    f=score(s,t)
    assert f==sum(max(abs(s[i]+s[j]),abs(t[i]+t[j]))+max(abs(s[i]-s[j]),abs(t[i]-t[j])) for i in range(n) for j in range(i+1,n))
    return f

if __name__=='__main__':
    seeds=int(sys.argv[1]) if len(sys.argv)>1 else 400
    start=int(sys.argv[2]) if len(sys.argv)>2 else 30
    stop=int(sys.argv[3]) if len(sys.argv)>3 else 190
    saved={}
    for n in range(start,stop):
        best=(-10**30,None,None,None)
        for ix in range(seeds):
            seed=(n*1000003+ix*10973+27182818)
            s,t=candidate(n,seed)
            v=score(s,t);g=gap(n,v)
            if g>best[0]:best=(g,s,t,seed)
            if g>0:break
        g,s,t,seed=best
        if g>0:
            f=exact_verify(s,t)
            saved[str(n)]={'s':s,'t':t,'score':f,'gap_numerator':g,'seed':seed}
        print(n,'PASS' if g>0 else 'MISS','max_score',score(s,t),'margin=',g/2450,flush=True)
    (P/'SIGNED_PERMUTATION_WITNESSES.json').write_text(json.dumps(saved,separators=(',',':'))+'\n')
    print('found',len(saved),'of',stop-start,'range',start,stop-1)
