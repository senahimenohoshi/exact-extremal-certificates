#!/usr/bin/env python3
"""Exact 4-partite matching formulation of the one-bit D_n Bell bound.
All coefficients are integers; SciPy MILP only discovers signed-permutation witnesses.
Upper bounds use the rigorous 12:17 rational defect (or supplied a:b).
"""
import sys,time
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
import numpy as np

def solve(n,a=12,b=17,seconds=40):
 N=n*(n-1)*(2*n-1)//6
 delta=[min((b*j)%a,(-b*j)%a)**2 for j in range(n)]
 ub=((2*a*a+b*b)*N-sum(delta))//(a*b)
 budget=2*((2*a*a+b*b)*N-a*b*ub)-2*sum(delta)
 print(f'D{n} upper {ub}, excess budget {budget}',flush=True)
 edges=[];excesses=[]
 for j in range(n):
  for k in range(n):
   dm=delta[j]+delta[k]
   for u in range(n):
    for v in range(n):
     f=max(j,k)*(u+v)+min(j,k)*abs(u-v)
     c=2*a*a*(u*u+v*v)+b*b*(j*j+k*k)-2*a*b*f
     extra=c-dm
     if 0<=extra<=budget:
      edges.append((j,k,u,v));excesses.append(extra)
 m=len(edges)
 print('candidate edges:',m,flush=True)
 rows=np.empty(4*m+sum(1 for i in excesses if i),dtype='int32');cols=np.empty_like(rows);data=np.empty(4*m+sum(1 for i in excesses if i),dtype='float64')
 ii=0
 for v,(j,k,u,t) in enumerate(edges):
  for row in [j,n+k,2*n+u,3*n+t]:rows[ii]=row;cols[ii]=v;data[ii]=1.;ii+=1
  if excesses[v]:rows[ii]=4*n;cols[ii]=v;data[ii]=float(excesses[v]);ii+=1
 A=coo_matrix((data,(rows,cols)),shape=(4*n+1,m)).tocsr()
 lo=np.r_[np.ones(4*n),0.];hi=np.r_[np.ones(4*n),float(budget)]
 tm=time.time()
 res=milp(np.zeros(m),integrality=np.ones(m),bounds=Bounds(np.zeros(m),np.ones(m)),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0})
 print('n',n,'status',res.status,'message',res.message,'nodes',res.mip_node_count,'elapsed',round(time.time()-tm,2),flush=True)
 if res.x is None:return None
 selected=[i for i,x in enumerate(res.x) if x>.5]; assert len(selected)==n
 pairs=[edges[i] for i in selected];ex=sum(excesses[i] for i in selected)
 print('total excess',ex,'budget',budget,flush=True)
 # explicit 4 signed permutation reconstruction from arbitrary (j,k,u,v) optimized local choice
 p=[];q=[];s=[];t=[]
 for j,k,u,v in pairs:
  # choose s=+u, t=+v if j>=k, so sum gets high rank; if k>j choose opposite sign.
  s1=u; t1=v if j>=k else -v
  p1=(1 if s1+t1>=0 else -1)*j
  q1=(1 if s1-t1>=0 else -1)*k
  p.append(p1);q.append(q1);s.append(s1);t.append(t1)
 assert all(sorted(map(abs,x))==list(range(n)) for x in [p,q,s,t])
 F=sum(p[i]*(s[i]+t[i])+q[i]*(s[i]-t[i]) for i in range(n))
 assert F<=ub and F==ub,('F mismatch',F,ub)
 order=sorted(range(n),key=lambda i:abs(s[i]))
 tn=[t[i] for i in order]
 # s were constructed nonnegative already
 assert all(s[i]==j for j,i in enumerate(order))
 print('PROVED: L_D('+str(n)+') = '+str(F),'t=',tuple(tn),flush=True)
 return F,tn
if __name__=='__main__':
 n=int(sys.argv[1]) if len(sys.argv)>1 else 21
 sec=int(sys.argv[2]) if len(sys.argv)>2 else 40
 solve(n,seconds=sec)
