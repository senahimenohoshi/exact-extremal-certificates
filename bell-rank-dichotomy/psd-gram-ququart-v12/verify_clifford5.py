"""Independent numerical verification of 5 real vectors -> 4x4 Clifford projectors."""
import numpy as np
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.]);I=np.eye(2)
G=np.array([np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y),np.kron(Z,Z)])
for i in range(5):
 for j in range(5):
  want=2*np.eye(4) if i==j else np.zeros((4,4))
  assert np.allclose(G[i]@G[j]+G[j]@G[i],want)
rng=np.random.default_rng(20261127)
a=rng.normal(size=5);a/=np.linalg.norm(a)
b=rng.normal(size=5);b/=np.linalg.norm(b)
A=np.einsum('i,iab->ab',a,G);B=np.einsum('i,iab->ab',b,G)
assert np.allclose(A@A,np.eye(4));assert np.allclose(B@B,np.eye(4))
assert abs(np.trace(A@B).real/4-np.dot(a,b))<1e-13
print('PASS 5 Clifford generators and 4D maximally entangled correlator construction')
