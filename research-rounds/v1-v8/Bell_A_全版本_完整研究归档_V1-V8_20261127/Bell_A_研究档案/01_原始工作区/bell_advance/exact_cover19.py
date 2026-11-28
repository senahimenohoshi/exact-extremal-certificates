#!/usr/bin/env python3
"""Exact-cover test of simultaneous defect saturation for the n=19 D_n Gram Bell bound 5964.
Columns are counts of |u|, |v|, |s|, |t|; |u|=|s+t| and |v|=|s-t|.
"""
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import lil_matrix
n=19
K=[0,1,3,4,6,7,9,10,11,13,14,16,17,18,20,21,23,24,25]
assert sum(k*k for k in K)==2*sum(i*i for i in range(n))
edges=[]
for i,u in enumerate(K):
 for j,v in enumerate(K):
  if (u-v)%2: continue
  upper=(u+v)//2; lower=abs(u-v)//2
  if upper>=n:continue
  for a,b in {(upper,lower),(lower,upper)}:
   if a==b:continue # would require s and t equal absolute rank -> can never with u/v zero etc? actually allowed, include 
   edges.append((i,j,a,b))
# include other edges
for i,u in enumerate(K):
 for j,v in enumerate(K):
  if (u-v)%2: continue
  upper=(u+v)//2; lower=abs(u-v)//2
  if upper>=n:continue
  if upper==lower:edges.append((i,j,upper,lower))
print('n',n,'K',K,'num candidates',len(edges),flush=True)
m=len(edges)
C=lil_matrix((4*n,m),dtype=np.float64)
for index,(i,j,a,b) in enumerate(edges):
 for r in [i,n+j,2*n+a,3*n+b]:C[r,index]=1
obj=np.zeros(m)
res=milp(obj,integrality=np.ones(m),bounds=Bounds(np.zeros(m),np.ones(m)),constraints=LinearConstraint(C.tocsr(),np.ones(4*n),np.ones(4*n)),options={'time_limit':95,'mip_rel_gap':0.0})
print('status',res.status, res.message,'nodes',getattr(res,'mip_node_count',None),'dual',getattr(res,'mip_dual_bound',None),flush=True)
if res.x is not None:
 chosen=[edges[k] for k in range(m) if res.x[k]>.5]; print('chosen',chosen)
 s=[];t=[];p=[];q=[]
 for i,j,a,b in chosen:
  u,v=K[i],K[j]
  if a==(u+v)//2:vi=+v
  else:vi=-v
  s.append((u+vi)//2);t.append((u-vi)//2)
  # find inverse mapping j roots from nearest(17*j/12); q and p signs
  pi=next(x for x in range(n) if abs((17*x)/12-u)<0.51 and abs(12*u-17*x)==min(abs(12*k-17*x) for k in range(30)))
  qi=next(x for x in range(n) if abs((17*x)/12-v)<0.51 and abs(12*v-17*x)==min(abs(12*k-17*x) for k in range(30)))
  p.append(pi);q.append(qi if vi>=0 else -qi)
 assert sorted(map(abs,s))==list(range(n))
 assert sorted(map(abs,t))==list(range(n))
 assert sorted(map(abs,p))==list(range(n))
 assert sorted(map(abs,q))==list(range(n))
 F=sum(p[k]*(s[k]+t[k])+q[k]*(s[k]-t[k]) for k in range(n))
 print('SAT SOLUTION! F=',F,'s',s,'t',t,'p',p,'q',q,flush=True)
