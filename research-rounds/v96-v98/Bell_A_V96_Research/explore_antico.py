import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(8)
d=4
I=np.eye(4)
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.diag([1,-1]); I2=np.eye(2)
G=np.array([np.kron(sx,I2),np.kron(sy,I2),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)])
def randA(n):
    R=[]
    for _ in range(n):
        X=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        Q,_=np.linalg.qr(X)
        R.append(Q@np.diag([1,1,-1,-1])@Q.conj().T)
    return np.array(R)
def Qmat(a):
    ab=np.einsum('aij,bjk->abik',a,a,optimize=True)
    ab2=np.einsum('abij,abji->ab',ab,ab).real/4
    return (ab2+ab2.T)/2

def best(A):
    n=len(A)
    Q=Qmat(A)
    res=[]
    for _ in range(12):
        p=rng.dirichlet(np.ones(n))
        ans=minimize(lambda v: (float(v@Q@v),2*Q@v),p,jac=True,method='SLSQP',bounds=[(0,1)]*n,constraints=[{'type':'eq','fun':lambda x:x.sum()-1,'jac':lambda x:np.ones(len(x))}],options={'maxiter':400,'ftol':1e-11})
        res.append((ans.fun,ans.x))
    return min(res,key=lambda x:x[0])
print('5 gamma',best(G)[0])
for n in [7,10,16,24]:
    AA=randA(n)
    f,p=best(np.concatenate([AA,G]))
    print(n, 't4 minimum',f,'active',sum(p>1e-3))
