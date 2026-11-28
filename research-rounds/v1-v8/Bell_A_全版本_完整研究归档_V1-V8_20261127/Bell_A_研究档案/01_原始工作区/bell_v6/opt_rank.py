import numpy as np, math, sys

def roots(n):
    i,j=np.triu_indices(n,1)
    R=np.zeros((2*len(i),n),np.float64)
    p=np.arange(len(i))*2
    R[p,i]=1/np.sqrt(2); R[p,j]=1/np.sqrt(2)
    R[p+1,i]=1/np.sqrt(2);R[p+1,j]=-1/np.sqrt(2)
    return R

def optimize(n,k,nseed=25,steps=300):
 R=roots(n)
 m=len(R)
 rng=np.random.default_rng(20261127+k+n*100)
 best=0
 for b in range(nseed):
  U=rng.standard_normal((m,k));U/=np.linalg.norm(U,axis=1,keepdims=True)
  for it in range(steps):
   K=R.T@U
   Unew=R@K
   Unew/=np.linalg.norm(Unew,axis=1,keepdims=True)
   U=Unew
  K=R.T@U
  f=np.sum(K*K)
  best=max(best,f)
 return best

data={4:39,5:84,6:155,7:256,8:395,9:576,10:805,11:1088,12:1430,13:1837,14:2315,15:2870,16:3506,17:4230,18:5047,19:5964,20:6985,21:8116,22:9363,23:10732,24:12228,25:13857,26:15625,27:17537}
for n in [10,12,16,20,27,32,40,50,64,80]:
 ub=2*np.sqrt(2)*n*(n-1)*(2*n-1)/6
 out=[]
 for k in [3,5,7]:
  score=optimize(n,k,15 if n>40 else 45,200)
  out.append((k,round(score,5),round(score-(data.get(n) or ub),4)))
 print(n,'upper',ub,'L',data.get(n),'scores',out,flush=True)
