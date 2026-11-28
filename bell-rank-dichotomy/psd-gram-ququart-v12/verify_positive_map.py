from pathlib import Path
HERE=Path(__file__).resolve().parent
"""Finite numerical check of exact CP-superoperator formula on a fixed strategy.
No global optimization or proof is delegated to this script.
"""
import numpy as np
import sys
sys.path.insert(0,str(HERE/'deps'))
from v11_ququart_seesaw import roots
A=np.load(str(HERE/'ququart_best_symmetric_n20.npz'))['A']
R=roots(20);K=np.einsum('ri,rab->iab',R,A)
T=sum(np.kron(k,k.T) for k in K)
assert np.allclose(T,T.conj().T,atol=1e-7)
val=float(np.linalg.eigvalsh(T)[-1]);d=np.eye(4)/2
mes=float(np.vdot(d.ravel(),T@d.ravel()).real)
assert abs(val-mes)<1e-6
assert 6913.46<val<6913.48
# The map is Hilbert-Schmidt self-adjoint, but not necessarily PSD as a matrix.
assert float(np.linalg.eigvalsh(T)[0])<0
print('PASS D20 Hermitian 16x16 CP superoperator; top eigen',val)
print('PASS fixed-strategy state optimum = MES score',mes)
print('Minimum superoperator eigenvalue',float(np.linalg.eigvalsh(T)[0]))
print('Only the fixed-strategy state optimum is certified by this numerical diagonalization.')
