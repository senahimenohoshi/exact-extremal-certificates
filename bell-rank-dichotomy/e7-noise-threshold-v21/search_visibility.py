import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
import numpy as np, json, time
from scipy.optimize import linprog
from pathlib import Path
R=[]
from itertools import combinations
for i,j in combinations(range(8),2):R.append([2*((k==j)-(k==i)) for k in range(8)])
for tri in combinations(range(7),3):
 p=set(tri)|{7};R.append([1 if k in p else -1 for k in range(8)])
R=np.array(R,dtype=np.int16);S=(R@R.T//4).astype(np.int16);np.fill_diagonal(S,0)
assert set(np.unique(S))=={-1,0,1}; assert np.count_nonzero(S)==2016
rng=np.random.default_rng(710260)
records={}
def project(a,bit,b):
 corr=a[:,None]*b[bit,:]
 diag=int(np.trace(corr))
 off=int(np.sum(S*corr))
 key=(diag,off)
 if key not in records:records[key]=(a.copy(),bit.copy(),b.copy())
 return diag,off

def local(w, b=None, steps=100):
 if b is None: b=rng.choice(np.array([-1,1],dtype=np.int8),size=(2,63))
 b=b.copy()
 C=S.astype(float);C[np.diag_indices(63)]=w
 for i in range(steps):
  score=C@b.T
  choice=np.argmax(abs(score),axis=1)
  a=np.where(score[np.arange(63),choice]>=0,1,-1).astype(np.int8)
  bnext=np.empty_like(b)
  for t in [0,1]:
   value=C.T@(a*(choice==t));bnext[t]=np.where(value>=0,1,-1)
  if np.array_equal(bnext,b):break
  b=bnext
 score=C@b.T;choice=np.argmax(abs(score),axis=1);a=np.where(score[np.arange(63),choice]>=0,1,-1).astype(np.int8)
 val=project(a,choice,b)
 return val,(a,choice,b)

def best_eta():
 V=np.array(list(records),dtype=float)
 # sum w * diag/63 == sum w * off/1008 == eta. sum w<=1 (zero candidate). maximize eta
 a=V[:,0]/63.;c=V[:,1]/1008.
 z=linprog(-a,A_eq=np.array([a-c]),b_eq=[0],A_ub=np.ones((1,len(V))),b_ub=[1],bounds=(0,None),method='highs')
 if z.success:
  ix=np.flatnonzero(z.x>1e-7)
  return float(-z.fun),[(tuple(map(int,V[k])),float(z.x[k])) for k in ix],len(V)
 return None

start=time.time()
for w in [0,0.1,0.2,0.35,0.5,0.75,1,1.25,1.5,1.75,2,2.25,2.5,3,3.5,4,5,6,8,10,15,20,30,50,100,-1,-3]:
 best=-10**10
 for k in range(150):
  val,(a,m,b)=local(w)
  objective=val[1]+w*val[0]
  if objective>best:best=objective;warm=b
  if k%30==0:
   # correlated noisy warm
   z=warm.copy(); mask=rng.random(z.shape)<(0.05+0.2*rng.random());z[mask]*=-1
   local(w,z)
 print('w',w,'best',round(best,4),'seen',len(records),'eta',best_eta()[0],'elapsed',round(time.time()-start,2),flush=True)

eta,chosen,nrec=best_eta();print('BEST',eta,'chosen',chosen,'types',nrec)
raw=[]
for key,w in chosen:
 a,msg,b=records[key]
 raw.append({'diag':key[0],'off':key[1],'weight':w,'alice':a.tolist(),'msg':msg.tolist(),'bob':b.tolist()})
json.dump({'eta':eta,'chosen':raw},open(Path(__file__).with_name('visibility_candidate.json'),'w'),indent=2)
