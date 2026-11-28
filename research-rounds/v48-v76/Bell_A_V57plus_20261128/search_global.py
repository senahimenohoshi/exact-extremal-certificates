import numpy as np
from scipy.stats import qmc, norm
from scipy.optimize import differential_evolution, minimize
import sys,time
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.diag([1,-1]).astype(complex); I=np.eye(2)
g=[np.kron(sx,I),np.kron(sy,I),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)]
base=[np.eye(4), g[0],g[2],g[4],1j*g[0]@g[1],1j*g[2]@g[3]]
rngseed=int(sys.argv[1]) if len(sys.argv)>1 else 101
m=int(sys.argv[2]) if len(sys.argv)>2 else 10
U=qmc.Sobol(5, scramble=True, seed=rngseed).random_base2(m)
u=norm.ppf(U); u=u/np.linalg.norm(u,axis=1)[:,None]
y=np.einsum('ui,ijk->ujk',u,np.stack(g))

def loss(x):
 X=np.einsum('i,ijk->jk',x,np.stack(base)); A=y-X[None,:,:]
 val=np.abs(np.linalg.eigvalsh(A)).sum(axis=-1).mean()/4
 q=x@x; F=val-(36+12*q)/35
 return -F

start=time.time(); opt=differential_evolution(loss,[(-2,2)]*6,popsize=9,maxiter=85,polish=True,tol=1e-7,seed=rngseed,workers=1)
print('seed',rngseed,'m',m,'opt',opt.x,'F',-opt.fun,'time',time.time()-start, flush=True)
for pt in ([0,0,0,0,0,0],[0,0,0,1,0,0],[0,0,0,0,1,0],[0,1,0,0,0,0],[1,0,0,0,0,0]):
 print('pt',pt,'F',-loss(np.array(pt)),flush=True)
