import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import differential_evolution, minimize
from scipy.optimize import brentq
C4=5.04703927537
Z,W=roots_legendre(100);W=W*0.75*(1-Z*Z)

def calc(x):
 b,p,h,r,a,c=x
 q=np.dot(x,x); t=np.linalg.norm([p,h,r]); alph=1+q
 R7=(b*r+a*c)**2+(b*a+c*r)**2+(b*c+a*r)**2 + b*b*(p*p+h*h)+a*a*h*h+c*c*p*p
 M2=4*R7
 trB=20*b*b+12*(a*a+c*c)
 if t>1e-10:
  Bpar=4*(b*b+(c*c*p*p+a*a*h*h+(a*a+c*c)*r*r)/t**2)
  Ae=4*(b*b*t*t+c*c*p*p+a*a*h*h+(a*a+c*c)*r*r+3*a*b*c*r)/t
 else: Bpar=0;Ae=0
 trans=(trB-Bpar)/4 if t>1e-10 else trB/5
 Vz=M2 -2*Ae*Z + Bpar*Z**2 + trans*(1-Z**2) if t>1e-10 else M2+trB/5
 den=alph-2*t*Z
 ub=np.dot(W,np.sqrt(den)-Vz/(2*C4*den**1.5))
 plane=(36+12*q)/35
 return plane-ub,ub,plane

if __name__=='__main__':
 rng=np.random.default_rng(1);worst=(1e10,None)
 for i in range(10000):
  x=rng.normal(size=6);x*=rng.uniform(0.3,1.6)/np.linalg.norm(x)
  gap,_,_=calc(x)
  if gap<worst[0]:worst=(gap,x)
 print('random minimum gap',worst)
 for k in range(6):
  bnds=[(-1.6,1.6)]*6
  res=differential_evolution(lambda x:calc(x)[0],bnds,maxiter=150,popsize=14,tol=3e-8,seed=k,polish=True)
  print('DE',k,res.fun,np.round(res.x,6),flush=True)
