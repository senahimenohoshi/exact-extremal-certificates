import numpy as np
from scipy.special import roots_jacobi
from scipy.optimize import differential_evolution
z,w=roots_jacobi(150,1,1); w=w*0.75

def val(v):
 t,q=v
 if q<t*t or q<0:return 1000+(t*t-q)**2*1000
 U=np.sum(w*np.sqrt(1+q-2*t*z))
 bnd=U-4/17*(q-t*t)/(1+q+2*t)**1.5
 return ((36+12*q)/35-bnd)
for box in ([ (0,3),(0,12)],[(.475,2),(.475**2,5)],[(0,2),(0,5)]):
 opt=differential_evolution(val,box,popsize=12,maxiter=200,tol=1e-9)
 print('box',box,'q/t',opt.x,'min gap',opt.fun)
for t in [0.4,.475,.5,.6,.7,.8,.9,1,1.1,1.3,1.8]:
 qs=t*t+np.linspace(0,2,3000)
 ds=[val((t,q)) for q in qs]
 print('t',t,'min',min(ds),'at q',qs[np.argmin(ds)])
