import numpy as np,sys
from scipy.optimize import minimize
n=int(sys.argv[1]); reps=20;rng=np.random.default_rng(2027);ii,jj=np.triu_indices(n,1)
def f(z):
 b=z.reshape(n,5);v=b[ii]+b[jj];w=b[ii]-b[jj];lv=np.maximum(np.linalg.norm(v,axis=1),1e-16);lw=np.maximum(np.linalg.norm(w,axis=1),1e-16)
 S=lv.sum()+lw.sum();N=np.sum(b*b)
 g=np.zeros_like(b);np.add.at(g,ii,v/lv[:,None]+w/lw[:,None]);np.add.at(g,jj,v/lv[:,None]-w/lw[:,None]);return -(S*S/(2*N)),-(S/N*g-S*S/N**2*b).ravel()
best=0
for i in range(reps):
 z=rng.normal(size=n*5);r=minimize(f,z,jac=True,method='L-BFGS-B',options={'maxiter':700,'ftol':1e-13})
 if -r.fun>best:best=-r.fun
print('n',n,'k5',best)
