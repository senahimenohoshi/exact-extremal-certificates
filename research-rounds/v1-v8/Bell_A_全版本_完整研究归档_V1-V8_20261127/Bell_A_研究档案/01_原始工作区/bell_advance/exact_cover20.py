#!/usr/bin/env python3
"""Saturation-of-rational-defect exact-cover search for D20 candidate score 6985.
The 12:17 defect permits exactly one 24-point excursion from nearest integer;
parallelogram norm forces one of two arrangements in the sums and differences.
Uses SciPy/HiGHS MILP only to discover a witness; final certificate is pure integers.
"""
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import lil_matrix
n=20
def solve_case(case, shift_side,tie_side,limit=25):
 K=[[round(17*j/12) for j in range(n)] for _ in range(2)]
 # beware Python round ties use banker -> j6=8 j18=26, reset
 for side in range(2):K[side][6]=8;K[side][18]=25
 if case==1:
  K[shift_side][1]=2
  K[tie_side][6]=9
 elif case==2:
  K[shift_side][11]=15
  K[tie_side][18]=26
 assert sum(x*x for v in K for x in v)==4*sum(j*j for j in range(n)), (case,K)
 edges=[]
 for i,u in enumerate(K[0]):
  for j,v in enumerate(K[1]):
   if (u-v)%2:continue
   hi=(u+v)//2;lo=abs(u-v)//2
   if hi>=n: continue
   for x,y in {(hi,lo),(lo,hi)}:edges.append((i,j,x,y))
 m=len(edges)
 C=lil_matrix((4*n,m),dtype=np.float64)
 for k,(i,j,x,y) in enumerate(edges):
  C[i,k]=C[n+j,k]=C[2*n+x,k]=C[3*n+y,k]=1
 res=milp(np.zeros(m),integrality=np.ones(m),bounds=Bounds(np.zeros(m),np.ones(m)),constraints=LinearConstraint(C.tocsr(),np.ones(4*n),np.ones(4*n)),options={'time_limit':limit,'mip_rel_gap':0.0})
 print('case',case,'shift_side',shift_side,'tie_side',tie_side,'status',res.status,'nodes',res.mip_node_count,'edges',m,flush=True)
 if res.x is None:return
 chosen=[edges[k] for k in range(m) if res.x[k]>.5]
 s=[];t=[];p=[];q=[]
 for i,j,x,y in chosen:
  u,v=K[0][i],K[1][j]
  vsign=v if x==((u+v)//2) else -v
  # if x=high but u<v, s still positive u+v, t might negative, fine
  s.append((u+vsign)//2);t.append((u-vsign)//2)
  p.append(i);q.append(j if vsign>=0 else -j)
 assert sorted(map(abs,s))==list(range(n))
 assert sorted(map(abs,t))==list(range(n))
 assert sorted(map(abs,p))==list(range(n))
 assert sorted(map(abs,q))==list(range(n))
 F=sum(p[k]*(s[k]+t[k])+q[k]*(s[k]-t[k]) for k in range(n))
 print('FOUND F=',F,'s=',s,'t=',t,'p=',p,'q=',q,flush=True)
 order=sorted(range(n),key=lambda k:abs(s[k]))
 tnorm=[t[k]*(1 if s[k]>=0 else -1) for k in order]
 print('NORMALIZED',tnorm,flush=True)
 return (F,tnorm)
if __name__=='__main__':
 for case in (1,2):
  for a in (0,1):
   for b in (0,1):
    if solve_case(case,a,b):quit()
