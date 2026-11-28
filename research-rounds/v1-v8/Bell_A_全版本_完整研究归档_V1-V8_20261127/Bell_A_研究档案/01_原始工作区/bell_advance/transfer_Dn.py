from math import floor, sqrt, gcd
import random
from itertools import combinations

def N(n):return n*(n-1)*(2*n-1)//6

def defect(n,a,b):
    return sum(min((b*j)%a, a-((b*j)%a))**2 for j in range(n))

def bound(n,A=80):
    nn=N(n)
    out=[]
    for a in range(1,A+1):
        for b in range(a,2*a+1):
            if gcd(a,b)!=1:continue
            L=defect(n,a,b)
            # integer exact upper bound
            U=((2*a*a+b*b)*nn-L)//(a*b)
            out.append((U,a,b,L))
    return sorted(out)[:5]

def val(p,t):
    sm=0
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            sm+=max(abs(p[i]+p[j]),abs(t[i]+t[j]))+max(abs(p[i]-p[j]),abs(t[i]-t[j]))
    return sm

def optimize(n,restarts=200,seed=7):
    rng=random.Random(seed+n)
    p=tuple(range(n))
    best=(-1,())
    pool=[]
    for k in range(restarts):
        if k<4 or not pool or rng.random()<.38:
            t=list(range(n))
            rng.shuffle(t)
            for j in range(n):
                if rng.randrange(2):t[j]=-t[j]
        else:
            t=list(pool[rng.randrange(min(8,len(pool)))][1])
            for j in range(rng.randint(1,4)):
                if rng.random()<.33:
                    i=rng.randrange(n);t[i]=-t[i]
                else:
                    i,j=rng.sample(range(n),2);t[i],t[j]=t[j],t[i]
        sc=val(p,t)
        for it in range(n*5):
            changes=[]
            for i in range(n):
                t[i]=-t[i]
                new=val(p,t)
                t[i]=-t[i]
                if new>sc:changes.append((new,('flip',i)))
            for i in range(n):
                for j in range(i+1,n):
                    t[i],t[j]=t[j],t[i]
                    new=val(p,t)
                    t[i],t[j]=t[j],t[i]
                    if new>sc:changes.append((new,('swap',i,j)))
            if not changes:break
            top=max(s for s,_ in changes)
            choose=rng.choice([c for s,c in changes if s==top])
            if choose[0]=='flip':t[choose[1]]=-t[choose[1]]
            else:t[choose[1]],t[choose[2]]=t[choose[2]],t[choose[1]]
            sc=top
        if sc>best[0]:best=(sc,tuple(t))
        pool.append((sc,tuple(t)))
        pool.sort(reverse=True)
        pool=pool[:15]
        if best[0] >= bound(n,10)[0][0]:break
    return best

if __name__=='__main__':
    for n in range(4,17):
        u=bound(n,40)
        w,t=optimize(n,restarts=40)
        print(n,'N',N(n), 'cauchy',floor(2*sqrt(2)*N(n)), 'bound',u[0], 'witness',w, 'gap',u[0][0]-w, 't',t,flush=True)
