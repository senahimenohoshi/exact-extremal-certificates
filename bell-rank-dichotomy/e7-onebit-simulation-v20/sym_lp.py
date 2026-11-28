import numpy as np
from scipy.optimize import linprog
from pathlib import Path
D=np.load(Path(__file__).with_name('orbits.npz'));oi=D['orbit_idx'];fac=D['factor'];G=D['G'];K=int(oi.max()+1)
mask=np.stack([(oi==k)*fac for k in range(K)]).astype(np.float64)
counts=np.array([(oi==k).sum() for k in range(K)])
W=mask/counts[:,None,None]
target=np.array([np.sum(W[k]*G) for k in range(K)])
print('target',target,'counts',counts)
rng=np.random.default_rng(20261128)
V=[];meta=[]; unique=set()
def add(b,a,m):
    E=a[:,None]*b[m,:]
    c=np.einsum('kij,ij->k',W,E,optimize=True)
    key=tuple(np.rint(c*480).astype(int))
    if key not in unique:
        unique.add(key);V.append(c);meta.append((b.copy(),a.copy(),m.copy()))
    return c

def local(co,b=None,steps=60):
    if b is None: b=rng.choice([-1,1],size=(2,62))
    b=b.copy(); past=-1e20
    for it in range(steps):
        u=co@b.T
        m=(abs(u[:,1])>abs(u[:,0])).astype(int)
        a=np.where(u[np.arange(62),m]>=0,1,-1)
        c=add(b,a,m)
        score=float(np.sum(a*u[np.arange(62),m]))
        for k in range(2):
            yy=co.T@(a*(m==k))
            z=np.where(yy>=0,1,-1)
            b[k]=z
        if abs(past-score)<1e-10: break
        past=score
    u=co@b.T; m=(abs(u[:,1])>abs(u[:,0])).astype(int);a=np.where(u[np.arange(62),m]>=0,1,-1)
    return add(b,a,m)

for st in range(450):
    x=rng.normal(size=K)
    if st%10==0: x=target+rng.normal(size=K)*.2
    co=np.einsum('k,kij->ij',x,W)
    for k in range(5 if st<80 else 2):
        local(co)
    if st%50==0:
        arr=np.array(V)
        res=linprog(np.zeros(len(arr)),A_eq=np.vstack([arr.T,np.ones(len(arr))]),b_eq=np.r_[target,1],bounds=(0,None),method='highs')
        print('iteration',st,'vertices',len(V),'LP',res.status,res.message[:30],flush=True)
        if res.success:
            print('FEASIBLE',np.where(res.x>1e-8)[0],res.x[res.x>1e-8]);break
arr=np.asarray(V)
res=linprog(np.zeros(len(arr)),A_eq=np.vstack([arr.T,np.ones(len(arr))]),b_eq=np.r_[target,1],bounds=(0,None),method='highs')
print('final',len(arr),res.status,res.message)
if res.success:
    inds=np.where(res.x>1e-8)[0]
    np.savez(Path(__file__).with_name('model_prelim.npz'),coeff=res.x[inds],verts=arr[inds],B=np.stack([meta[i][0] for i in inds]),A=np.stack([meta[i][1] for i in inds]),msg=np.stack([meta[i][2] for i in inds]))
else:
    # find sep x with projection beyond conv(V), via dual LP max diff in target with norm infinity <=1
    xres=linprog(np.r_[np.zeros(K), 1.],A_ub=np.c_[-arr,np.ones(len(arr))],b_ub=np.zeros(len(arr)),bounds=[(-1,1)]*K+[(None,None)],method='highs')
    # constraints? (-arr*x)+u<=0 -> u<=arr*x, objective min u => unbounded. use maximize target*x-u with arr*x<=u
    ce=np.r_[-target,1.]
    lp=linprog(ce,A_ub=np.c_[arr,-np.ones(len(arr))],b_ub=np.zeros(len(arr)),bounds=[(-1,1)]*K+[(None,None)],method='highs')
    print('sep',lp.success, 'gap',-lp.fun if lp.success else None,'x',lp.x if lp.success else None)
np.savez(Path(__file__).with_name('all_vertices.npz'),V=arr,target=target)
