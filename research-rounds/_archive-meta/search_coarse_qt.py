import numpy as np
from scipy.special import roots_legendre
C=5.04703927537
z,w=roots_legendre(64);w=w*0.75*(1-z*z)
worst=(999,None)
for q in np.linspace(0.216,2.292,350):
 for t in np.linspace(0,np.sqrt(q),200):
  integ=w@np.sqrt(1+q-2*t*z)
  low=1.2*(q-t*t)/(C*(1+q+2*t)**1.5)
  gap=(36+12*q)/35 -integ+low
  if gap<worst[0]:worst=(gap,(q,t))
print('minimum gap crude',worst)
for tmax in [.1,.2,.3,.4,.5,.6,.7,.8,.9,1.0]:
 mn=(999,None)
 for q in np.linspace(0.216,2.292,400):
  for t in np.linspace(0,min(np.sqrt(q),tmax),100):
   g=(36+12*q)/35 - w@np.sqrt(1+q-2*t*z) +1.2*(q-t*t)/(C*(1+q+2*t)**1.5)
   if g<mn[0]:mn=(g,(q,t))
 print('tmax',tmax,'gap',mn)
