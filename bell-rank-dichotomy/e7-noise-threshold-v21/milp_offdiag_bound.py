"""Exploratory exact MILP formulation for max off-diagonal E7 one-bit score.
Not a certificate unless solver explicitly returns status 0 / a rigorous optimality gap.
"""
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import lil_matrix
from itertools import combinations
import time
R=[]
for i,j in combinations(range(8),2):R.append([2*((k==j)-(k==i)) for k in range(8)])
for tri in combinations(range(7),3):
 p=set(tri)|{7};R.append([1 if k in p else -1 for k in range(8)])
R=np.array(R,dtype=np.int64)
S=R@R.T//4; np.fill_diagonal(S,0)
assert np.all(np.sum(np.abs(S),axis=1)==32)
# binary x: b=2x-1, 126 vars, binary branch assignments u_i,t 252, integer z_i = max absolute row response / 2 63.
N=126+63*4+63
C=np.zeros(N);C[126+252:]=-1
lo=np.zeros(N);hi=np.r_[np.ones(126+252),np.ones(63)*16]
integer=np.ones(N,dtype=int)
# each row branch uses y_i=dot(S_i, b_msg)/2 = sum S_ij x_j - sum S_ij/2 (integer)
# z_i <= sign * y_i + 32 (1-u_i,t)
A=lil_matrix((63*4+63,N),dtype=float)
upper=np.zeros(A.shape[0]);lower=np.full(A.shape[0],-np.inf)
for i in range(63):
 for t in range(4):
  row=4*i+t
  sign=1 if t%2==0 else -1
  msg=t//2
  # z + 32 u - sign * sum S*x <= 32 - sign*sum S/2
  A[row,126+252+i]=1
  A[row,126+4*i+t]=32
  for j in range(63):
   if S[i,j]:A[row,63*msg+j]=-sign*S[i,j]
  upper[row]=32-sign*int(S[i].sum())/2
 A[252+i,126+4*i:126+4*i+4]=1
 lower[252+i]=1;upper[252+i]=1
m=LinearConstraint(A.tocsr(),lower,upper)
start=time.time()
res=milp(C,integrality=integer,bounds=Bounds(lo,hi),constraints=[m],options={'time_limit':55,'mip_rel_gap':0.0,'disp':False})
print('MILP',res.message,'elapsed',time.time()-start,'fun',res.fun,'bound',getattr(res,'mip_dual_bound',None),'gap',getattr(res,'mip_gap',None))
if res.x is not None:
 b=2*np.rint(res.x[:126]).reshape(2,63).astype(int)-1
 exact=sum(max(abs((S@b[0])[i]),abs((S@b[1])[i])) for i in range(63))
 print('FEASIBLE OFFDIAG',exact)
