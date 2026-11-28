#!/usr/bin/env python3
"""Numerical screening of whether the previously certified V15 scalar bound can close D16-D19.
This intentionally gives NO global proof, only candidate points that witness the bound's looseness.
"""
import math
from pathlib import Path
from scipy.optimize import differential_evolution
L={15:2870,16:3506,17:4230,18:5047,19:5964}
def deficit(n,v,z):
    mu=2/n;m=n*(n-1)/2;p2=1/n+v
    T=(z-p2)/2
    A=mu+math.sqrt(2*(n-2)/n*v)
    B=mu+(n-4)/(n-2)*math.sqrt((n-1)/n*v)
    J=(n-2)*v/(math.sqrt(mu)*(math.sqrt(B)+math.sqrt(mu))**2)
    if T<=0:return J
    lam=.2+math.sqrt(.8*max(z-.2,0));C=lam*p2-p2*p2
    X=max(T/A**1.5, (T**2.5/C**1.5) if C>0 else 0)
    return J+X+5*X**2/(4*m*math.sqrt(mu))
if __name__=='__main__':
    print('n,required_deficit,V15_candidate_deficit,v,z,certificate_status')
    for n in L:
        target=(n-1)*math.sqrt(2*n)-math.sqrt(2*L[n])
        opt=differential_evolution(lambda u:deficit(n,*u) if u[1]>=max(.2,1/n+u[0]) else 1e4,
          [(0,(n-1)/n),(.2,1)],seed=100+n,tol=1e-10,maxiter=500,popsize=15)
        print(f'{n},{target:.8f},{opt.fun:.8f},{opt.x[0]:.8f},{opt.x[1]:.8f},'+('potentially closes' if opt.fun>target else 'NOT CLOSED'))
