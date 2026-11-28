import numpy as np, sys, time
from scipy.special import roots_legendre
L={9:576,10:805,11:1088,12:1430,13:1837,14:2315,15:2870,16:3506,17:4230,18:5047,19:5964,20:6985,21:8116,22:9363,23:10732,24:12228,25:13857,26:15625,27:17537,31:26740,32:29459}
def optimize(n,k,restarts=100,steps=180,seed=4):
    rng=np.random.default_rng(seed+n*31+k*101)
    ii,jj=np.triu_indices(n,1)
    m=len(ii)
    best=-1; bestB=None
    for b in range(restarts):
        B=rng.standard_normal((n,k))
        for it in range(steps):
            xp=B[ii]+B[jj]; xm=B[ii]-B[jj]
            xp/=np.linalg.norm(xp,axis=1,keepdims=True)
            xm/=np.linalg.norm(xm,axis=1,keepdims=True)
            K=np.zeros((n,k));np.add.at(K,ii,(xp+xm));np.add.at(K,jj,(xp-xm))
            # stationary point of B iteration, with scaling
            B=K
            B/=np.linalg.norm(B)
        xp=B[ii]+B[jj]; xm=B[ii]-B[jj]
        S=np.linalg.norm(xp,axis=1).sum()+np.linalg.norm(xm,axis=1).sum()
        val=S*S/2
        if val>best:best=val;bestB=B.copy()
    return best,bestB
if __name__=='__main__':
 for n in [10,11,12,13,14,15,16,18,20,24,28,32,40,60]:
    vals=[]
    for k in [3,4,5,7]:
      st=time.monotonic(); z,B=optimize(n,k,45 if n<=20 else 20,180,6)
      ub=2**.5*n*(n-1)*(2*n-1)/3
      vals.append(f'k{k}: {z:.4f} diff {z-(L.get(n,ub)):+.4f}')
      if k==5 and (z>L.get(n,ub) or z>0.997*ub): np.savez(f'/mnt/data/rank5_n{n}.npz',B=B,score=z)
    print(n,'| '.join(vals),flush=True)
