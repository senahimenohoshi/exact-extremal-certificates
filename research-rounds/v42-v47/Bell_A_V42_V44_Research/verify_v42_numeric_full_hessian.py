"""Independent finite-difference QMC sanity check of V42 (NOT formal proof)."""
import numpy as np
from scipy.stats import qmc,norm
I=np.eye(2,dtype=complex); x=np.array([[0,1],[1,0]],complex);y=np.array([[0,-1j],[1j,0]],complex);z=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(x,I),np.kron(y,I),np.kron(z,x),np.kron(z,y),np.kron(z,z)])
B15=1j*G[0]@G[4]; B12=1j*G[0]@G[1]
ns=2**16
zz=norm.ppf(qmc.Sobol(5,scramble=True,seed=173).random_base2(16));u=zz/np.linalg.norm(zz,axis=1)[:,None]
Gu=np.einsum('ni,ijk->njk',u,G)
X0=G[4]

def U(X): return np.sum(np.abs(np.linalg.eigvalsh(Gu-X)),axis=1).mean()/4
u0=U(X0)
for name,H,anticipated in [
 ('scalar',np.eye(4),0),('spin_radial',G[4],16/35),('spin_tangent',G[0],24/35),
 ('bivector_tangent',B12,8/35),('bivector_radial',B15,16/35)
]:
 eps=.05
 Hess=(U(X0+eps*H)+U(X0-eps*H)-2*u0)/eps**2
 print(name, 'QMC Hess U',round(Hess,6),'analytic',round(anticipated,6),'difference',round(Hess-anticipated,6))
 assert abs(Hess-anticipated)<.02
