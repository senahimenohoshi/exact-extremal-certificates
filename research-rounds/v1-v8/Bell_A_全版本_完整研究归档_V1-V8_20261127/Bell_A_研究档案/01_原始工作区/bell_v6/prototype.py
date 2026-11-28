import numpy as np, math
from scipy.special import hyp2f1

def gaussian_score(n,k,seed):
    g=np.random.default_rng(seed).standard_normal((n,k))
    i,j=np.triu_indices(n,1)
    gp=g[i]+g[j];gm=g[i]-g[j]
    gp=gp/np.linalg.norm(gp,axis=1,keepdims=True)
    gm=gm/np.linalg.norm(gm,axis=1,keepdims=True)
    s=np.zeros((n,k))
    np.add.at(s,i,(gp+gm)*2**(-.5));np.add.at(s,j,(gp-gm)*2**(-.5))
    return np.sum(s*s)

def g_formula(k,rho=.5):
 return 2/k*(math.gamma((k+1)/2)/math.gamma(k/2))**2*rho*hyp2f1(.5,.5,k/2+1,rho*rho)
for n in [10,50,197,250,400]:
    k=7;m=n*(n-1)
    expectation=m*(1+2*(n-2)*g_formula(k))
    ub=2*2**.5*n*(n-1)*(2*n-1)/6
    arr=np.array([gaussian_score(n,k,seed) for seed in range(50)])
    print(n,'expected',round(expectation,3),'UB',round(ub,3),'mean',round(arr.mean(),3),'sd',round(arr.std(),3),'best',round(arr.max(),3),'passing',sum(arr>ub))
