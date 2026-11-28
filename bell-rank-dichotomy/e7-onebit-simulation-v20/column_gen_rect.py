import numpy as np,json,time
from scipy.optimize import linprog
from pathlib import Path
D=np.load(Path(__file__).with_name('orbits_rect.npz'));oi=D['orbit_idx'];f=D['factor'];G=D['G'];K=int(oi.max()+1)
counts=np.array([(oi==k).sum() for k in range(K)])
T=np.stack([np.where(oi==k,f,0).astype(np.int16) for k in range(K)])
W=T/counts[:,None,None]
target=np.einsum('kij,ij->k',W,G)
RNG=np.random.default_rng(230519)
verts=[];recs=[];keys=set()
def proj(b,a,msg):
 E=a[:,None]*b[msg,:]
 nums=np.einsum('kij,ij->k',T,E,optimize=True).astype(int)
 c=nums/counts
 key=tuple(int(j) for j in nums)
 if key not in keys:
  verts.append(c);recs.append((nums,b.copy(),a.copy(),msg.copy()));keys.add(key)
 return c

def loc(C,b=None):
 if b is None:b=RNG.choice([-1,1],size=(2,63))
 b=b.copy()
 for z in range(80):
  r=C@b.T
  msg=np.argmax(np.abs(r),axis=1)
  a=np.where(r[np.arange(62),msg]>=0,1,-1)
  b2=b.copy()
  for k in (0,1):
   vv=C.T@(a*(msg==k))
   b2[k]=np.where(vv>=0,1,-1)
  if np.array_equal(b2,b):break
  b=b2
 r=C@b.T;msg=np.argmax(np.abs(r),axis=1);a=np.where(r[np.arange(62),msg]>=0,1,-1)
 c=proj(b,a,msg)
 return float((C*(a[:,None]*b[msg,:])).sum()),c,b

def primal():
 a=np.array(verts)
 res=linprog(np.zeros(len(a)),A_eq=np.vstack((a.T,np.ones(len(a)))),b_eq=np.r_[target,1],bounds=(0,None),method='highs')
 return res

def dual():
 a=np.array(verts)
 res=linprog(np.r_[-target,1],A_ub=np.c_[a,-np.ones(len(a))],b_ub=np.zeros(len(a)),bounds=[(-1,1)]*K+[(None,None)],method='highs')
 return res
for i in range(16):
 x=RNG.normal(size=K)
 C=np.einsum('k,kij->ij',x,W)
 for j in range(10):loc(C)
for iteration in range(70):
 r=primal()
 if r.success:
  print('FEASIBLE!',iteration,'len',len(verts),flush=True)
  inds=np.where(r.x>1e-8)[0]
  with open(Path(__file__).with_name('model_rect.json'),'w') as h:
   json.dump({'indices':inds.tolist(),'weights':r.x[inds].tolist(),'target':target.tolist(),'counts':counts.tolist(),
      'strategies':[{'nums':recs[t][0].tolist(),'bob':recs[t][1].tolist(),'alice':recs[t][2].tolist(),'msg':recs[t][3].tolist()} for t in inds]},h)
  break
 z=dual();x=z.x[:K]
 C=np.einsum('k,kij->ij',x,W)
 q=float(x@target)
 top=-1e10;before=len(verts)
 for j in range(320 if iteration<30 else 500):
  val,c,b=loc(C)
  if val>top:top=val
  if j%30==0:
    loc(C,b.copy())
 if iteration%1==0:print('iter',iteration,'vertices',len(verts),'old_gap',-z.fun,'new_heur_gap',q-top,'added',len(verts)-before,flush=True)
 if len(verts)==before:
  print('NO NEW VERTICES',flush=True)
  break
else:print('END no feasible')
np.savez(Path(__file__).with_name('colgen_vertices_rect.npz'),v=np.array(verts),target=target)
