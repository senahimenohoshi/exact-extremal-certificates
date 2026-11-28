from pathlib import Path
HERE=Path(__file__).resolve().parent
import numpy as np
from scipy.optimize import minimize
n=20; k=5
rng=np.random.default_rng(9151)
ii,jj=np.triu_indices(n,1)
def calc(x,grad=True):
 x=x.reshape(n,k)
 plus=x[ii]+x[jj];minus=x[ii]-x[jj]
 lp=np.maximum(np.linalg.norm(plus,axis=1),1e-20)
 lm=np.maximum(np.linalg.norm(minus,axis=1),1e-20)
 S=np.sum(lp+lm);H=np.sum(x*x)
 Q=S*S/(2*H)
 if not grad:return Q
 plus/=lp[:,None]; minus/=lm[:,None]
 der=np.zeros_like(x)
 np.add.at(der,ii,plus+minus)
 np.add.at(der,jj,plus-minus)
 gradQ=S/H*der -S*S/H**2*x
 return -Q,-gradQ.ravel()
best=0
for rep in range(12):
 x=rng.normal(size=(n,k)); x/=np.linalg.norm(x)
 result=minimize(calc,x.ravel(),method='L-BFGS-B',jac=True,options={'maxiter':1000,'ftol':3e-14,'gtol':1e-8})
 score=-result.fun
 if score>best:
  best=score;np.savez(str(HERE/'rank5_n20_best.npz'),b=result.x.reshape(n,k),score=score)
 print('rep',rep,'score',round(score,10),'best',round(best,10),'nit',result.nit,flush=True)
