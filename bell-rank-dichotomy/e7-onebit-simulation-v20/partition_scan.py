import numpy as np
from itertools import combinations
R=[]
for i,j in combinations(range(8),2):R.append([2*((k==j)-(k==i)) for k in range(8)])
for tri in combinations(range(7),3):
 t=set(tri)|{7};R.append([1 if k in t else -1 for k in range(8)])
R=np.asarray(R);G=R@R.T/8
rng=np.random.default_rng(1224)
def onebit(C,tries=100):
 m,n=C.shape;best=-1e9
 for k in range(tries):
  b=rng.choice([-1,1],size=(2,n))
  for t in range(70):
   a=C@b.T;which=np.argmax(abs(a),axis=1)
   sign=np.where(a[np.arange(m),which]>=0,1,-1)
   nb=np.stack([np.where(C.T@(sign*(which==z))>=0,1,-1) for z in (0,1)])
   if np.array_equal(b,nb):break
   b=nb
  v=np.sum(np.max(abs(C@b.T),axis=1))
  best=max(v,best)
 return best
for (na,nb) in [(30,30),(31,32),(32,31),(40,23),(50,13),(62,1)]:
 gaps=[]
 for trial in range(5):
  ind=rng.permutation(63);A=ind[:na];B=ind[na:na+nb]
  C=G[np.ix_(A,B)]
  q=float((C*C).sum());l=onebit(C,tries=80)
  gaps.append((q-l,q,l))
 print((na,nb),'quantum minus classical feasible',gaps,flush=True)
