import numpy as np
from fractions import Fraction
H=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],float)
D=np.diag([-1,1,1,1]); U=np.vstack([np.eye(4),H/2,H@D/2])
assert np.allclose(U@U.T, (U@U.T))
from scipy.special import gammaln
import math

def sphere_e(k):
 return math.exp((k-1)*math.log(2)+2*gammaln(k/2)-0.5*math.log(math.pi)-gammaln(k-0.5))
ref=2*sphere_e(7)-math.sqrt(2)
print('required within-block 72 energy >',ref)
rng=np.random.default_rng(731834)

def mkR():
 vs=rng.integers(-4,5,size=(3,4))
 R=np.eye(4)
 for v in vs:
  z=v@v
  if z>0:R=(np.eye(4)-2*np.outer(v,v)/z)@R
 return R,vs

def E(x):
 z=np.clip(x@x.T,-1,1)
 np.fill_diagonal(z,1)
 return np.sqrt(1+np.sqrt(np.maximum(0,1-z*z))).mean()

best=(-1,None,None)
for rep in range(15000):
 out=[U];par=[]
 for k in range(5):
  R,v=mkR();out.append(U@R.T);par.append(v)
 x=np.vstack(out);score=E(x)
 if score>best[0]:
  best=(score,par,rep)
  if score>ref:
   print('BEAT',rep,score,'gap',score-ref,flush=True)
  if rep%100==0:print('best',rep,score,flush=True)
print('FINAL',best[0],best[2], 'gap',best[0]-ref)
np.savez('/mnt/data/mub_block_witness.npz',par=np.array(best[1],dtype=np.int64),best=np.array(best[0]))
