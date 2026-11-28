import numpy as np
rng=np.random.default_rng(20261129)
I2=np.eye(2,dtype=complex)
sx=np.array([[0,1],[1,0]],complex)
sy=np.array([[0,-1j],[1j,0]],complex)
sz=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(sx,I2),np.kron(sy,I2),np.kron(sz,sx),np.kron(sz,sy),np.kron(sz,sz)])
T=[]; edges=[]
for i in range(5):
 for j in range(i+1,5):
  T.append(1j*G[i]@G[j]);edges.append((i,j))
for i in range(5):
 T.append(G[i]);edges.append((i,5))
T=np.array(T)
assert np.max(np.abs(np.einsum('aij,bji->ab',T,T)/4-np.eye(15)))<1e-12

def sample():
 x=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
 Q,_=np.linalg.qr(x)
 A=Q@np.diag([1,1,-1,-1])@Q.conj().T
 return (A+A.conj().T)/2

def aform(A):
 coeff=np.einsum('aij,ji->a',T,A).real/4
 mat=np.zeros((6,6),dtype=float)
 for val,(i,j) in zip(coeff,edges): mat[i,j]=val;mat[j,i]=-val
 return coeff,mat

def Pa(mat):return mat@mat.T

err_simple=err_pair=err_gram=0
for i in range(500):
 A=sample(); B=sample()
 a,amat=aform(A); b,bmat=aform(B)
 # For simple 2-form normalized, P=aa^T from skew matrix, P^2=P
 P=Pa(amat); Q=Pa(bmat)
 err_simple=max(err_simple,np.max(abs(P@P-P)),np.max(abs(Q@Q-Q)))
 q=np.trace(A@B@A@B).real/4
 cq=1-2*np.trace(P@Q).real+4*(a@b)**2
 err_pair=max(err_pair,abs(q-cq))
 c=np.trace(A@B).real/4
 v=np.trace(((A@B+B@A)/2-c*np.eye(4))**2).real/4
 err_gram=max(err_gram,abs(c-a@b),abs(v-(1-q)/2-c*c+1))
print('projection defect',err_simple,'q identity defect',err_pair,'inner product error',err_gram)
assert err_simple<1e-10 and err_pair<1e-10

# Gamma 5 uniform exactly
AA=G
c=np.einsum('aij,bji->ab',AA,AA).real/4
mat=np.einsum('aij,bjk->abik',AA,AA)
q=np.einsum('abij,abji->ab',mat,mat).real/4
Q=q.mean();m2=(c*c).mean();v=.5+.5*Q-m2
print('gamma5 Q, m2, defect, sum:',Q,m2,v,m2+v)
assert abs(Q+3/5)<1e-12 and abs(m2-1/5)<1e-12 and abs(v)<1e-12
