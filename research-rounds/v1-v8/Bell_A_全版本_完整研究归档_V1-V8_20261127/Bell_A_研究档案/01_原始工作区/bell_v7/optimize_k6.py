import numpy as np
from scipy.optimize import minimize

def energy(B,k=6):
 n=len(B);i,j=np.triu_indices(n,1)
 p=B[i]+B[j];q=B[i]-B[j]
 lp=np.linalg.norm(p,axis=1);lq=np.linalg.norm(q,axis=1)
 if min(lp.min(),lq.min())<1e-12:return -1e99, None
 S=(lp+lq).sum();H=(B*B).sum();f=S/np.sqrt(H)
 pp=p/lp[:,None];qq=q/lq[:,None]
 ds=np.zeros_like(B); np.add.at(ds,i,pp+qq);np.add.at(ds,j,pp-qq)
 grad=ds/np.sqrt(H)-S/H**1.5*B
 return f,grad

def opt(n=19,ns=140):
 rg=np.random.default_rng(555+n)
 best=(-1,None)
 try:
  import sys;sys.path.insert(0,'/mnt/data'); from rank_scan import optimize
  f,x=optimize(n,6,restarts=100,steps=250,seed=17)
  best=(f,x)
 except Exception as ex:print(ex)
 for s in range(ns):
  if s==0: x=best[1]
  elif s>0 and s%3==0: x=best[1]+rg.standard_normal(best[1].shape)*(0.1+0.4*rg.random())
  else: x=rg.standard_normal((n,6))
  def obj(v):
   vv=v.reshape(n,6);f,g=energy(vv)
   return -f,-g.ravel()
  res=minimize(obj,x.ravel(),method='L-BFGS-B', jac=True, options={'maxiter':420,'ftol':1e-12})
  f=-res.fun
  val=f*f/2
  if val>best[0]+1e-6:
    best=(val,res.x.reshape(n,6)); print('new best',s,'n',n,'val',val,flush=True)
  if s%25==0:print('n',n,'iter',s,'best',best[0],flush=True)
  if best[0]> {18:5047,19:5964,20:6985}.get(n,1e99):
    np.savez(f'/mnt/data/bell_v7/opt_k6_n{n}.npz',B=best[1], score=best[0]);print('VIOLATION',n,best[0]);break
 return best
if __name__=='__main__':
 for n in [19,18]:opt(n,350)
