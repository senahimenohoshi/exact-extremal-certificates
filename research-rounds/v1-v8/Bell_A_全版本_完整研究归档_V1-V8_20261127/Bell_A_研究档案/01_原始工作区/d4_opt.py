import numpy as np, time
from numpy.linalg import eigh
L={10:805,11:1088,12:1430,13:1837,14:2315,15:2870,16:3506,17:4230,18:5047,19:5964,20:6985,21:8116,22:9363,23:10732,24:12228,25:13857,26:15625,27:17537,31:26740,32:29459}
def sign_hermitian(A,threshold=0):
    ev,U=eigh(A)
    s=np.where(ev>=threshold,1.0,-1.0)
    return (U*s[...,None,:])@U.conj().swapaxes(-1,-2)
def optimize(n,d=4,restarts=20,steps=80,seed=123):
    rg=np.random.default_rng(seed+n*331+d*43)
    ii,jj=np.triu_indices(n,1)
    best=(-1,None,None)
    for j in range(restarts):
        B=rg.normal(size=(n,d,d))+1j*rg.normal(size=(n,d,d))
        B=(B+B.conj().swapaxes(1,2))/2
        if j==0:
          # clifford matrices gamma rank five
          sigx=np.array([[0,1],[1,0]],complex)
          sigy=np.array([[0,-1j],[1j,0]],complex)
          sigz=np.diag([1.,-1.]).astype(complex)
          I=np.eye(2)
          g=np.array([np.kron(sigx,I),np.kron(sigy,I),np.kron(sigz,sigx),np.kron(sigz,sigy),np.kron(sigz,sigz)])
          B=np.einsum('nq,qab->nab',rg.normal(size=(n,5)),g)
        B/=np.linalg.norm(B)
        for it in range(steps):
            Ap=sign_hermitian(B[ii]+B[jj]);Am=sign_hermitian(B[ii]-B[jj])
            K=np.zeros_like(B)
            np.add.at(K,ii,(Ap+Am)*2**-.5)
            np.add.at(K,jj,(Ap-Am)*2**-.5)
            B=K/np.linalg.norm(K)
        Ap=sign_hermitian(B[ii]+B[jj]);Am=sign_hermitian(B[ii]-B[jj])
        K=np.zeros_like(B);np.add.at(K,ii,(Ap+Am)*2**-.5);np.add.at(K,jj,(Ap-Am)*2**-.5)
        score=float(np.sum(np.real(K.conj()*K))/d)
        if score>best[0]:best=(score,B.copy(),j)
    return best
if __name__=='__main__':
 for n in [10,13,16,20,24,32,40]:
    st=time.monotonic()
    best,B,j=optimize(n,4,18,100)
    ub=2**.5*n*(n-1)*(2*n-1)/3
    print(n,round(best,8), 'L',L.get(n), 'gap', round(best-(L.get(n) or ub),6),'t',round(time.monotonic()-st,2), flush=True)
    np.savez(f'/mnt/data/q4_d4_n{n}.npz',B=B,score=best)
