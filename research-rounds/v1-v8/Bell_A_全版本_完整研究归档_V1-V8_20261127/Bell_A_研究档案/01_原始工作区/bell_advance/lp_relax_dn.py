import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import sys,time
n=int(sys.argv[1]) if len(sys.argv)>1 else 26
a,b=12,17
N=n*(n-1)*(2*n-1)//6
delta=[min((b*j)%a,(-b*j)%a)**2 for j in range(n)]
ub=((2*a*a+b*b)*N-sum(delta))//(a*b)
budget=2*((2*a*a+b*b)*N-a*b*ub)-2*sum(delta)
edges=[];extras=[]
for j in range(n):
 for k in range(n):
  dm=delta[j]+delta[k]
  for u in range(n):
   for v in range(n):
    f=max(j,k)*(u+v)+min(j,k)*abs(u-v)
    cc=2*a*a*(u*u+v*v)+b*b*(j*j+k*k)-2*a*b*f
    extra=cc-dm
    if extra>=0 and extra<=budget+24:
     edges.append((j,k,u,v));extras.append(extra)
print('n',n,'bound',ub,'budget',budget,'variables',len(edges),flush=True)
m=len(edges)
rows=[];cols=[]
for i,(j,k,u,v) in enumerate(edges):
 rows.extend((j,n+k,2*n+u,3*n+v));cols.extend((i,i,i,i))
A=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(4*n,m)).tocsr()
res=linprog(extras,A_eq=A,b_eq=np.ones(4*n),bounds=(0,1),method='highs',options={'time_limit':20})
print('LP status',res.message,'cost',res.fun,'excess ratio',res.fun/24 if res.fun is not None else 'n/a','budget',budget)
if res.success:
 print('positive variable count',np.sum(res.x>1e-9),'nonintegral vars',sum(1e-7<v<1-1e-7 for v in res.x));print('min reduced cost',np.min(res.lower.marginals))
