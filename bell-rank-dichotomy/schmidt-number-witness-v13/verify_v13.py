#!/usr/bin/env python3
"""Independent exact symbolic sanity tests for the PSD Bell 2d-1 bound.
The generic theorem is established by a written proof; finite tests are not proof.
The D_n n>=20 witness uses the separate V10 integer/Jensen certificate.
"""
import sympy as s
from fractions import Fraction
from pathlib import Path
I=s.I

def real_trace(z):
    return s.simplify(s.trace(z))

def adj(z):return z.conjugate().T

d=3; eye=s.eye(d)
# rational, nontrivial Hermitian involutions: complex Householder reflections
ws=[s.Matrix([1,2*I,1]),s.Matrix([2,1+I,0]),s.Matrix([1-I,1,2]),
    s.Matrix([0,1,1+I]),s.Matrix([1,2,3*I]),s.Matrix([2+I,1,1-I])]
A=[eye-2*w*adj(w)/s.simplify((adj(w)*w)[0]) for w in ws]
assert all(s.simplify(adj(a)-a)==s.zeros(d) and s.simplify(a*a-eye)==s.zeros(d) for a in A)
R=s.Matrix([[1,2],[-1,0],[0,1],[1,-2],[2,1],[-2,2]])
K=[s.simplify(sum((R[i,j]*A[i] for i in range(len(A))),s.zeros(d))) for j in range(R.cols)]
D=s.diag(s.Rational(3,5),s.Rational(4,5),0)
score=sum(real_trace(D*k*D*k) for k in K)
operator=sum(real_trace(D**2*k**2) for k in K)
comm=sum(real_trace(adj(D*k-k*D)*(D*k-k*D)) for k in K)
assert s.simplify(score-operator+comm/2)==0
assert comm>0
# Every A_i|psi> lies in codimension one real hyperplane Im<psi,A_i psi>=0.
for e in (s.eye(d).col(0),s.eye(d).col(1),s.eye(d).col(2)):
  assert all(s.simplify(s.im((adj(e)*a*e)[0]))==0 for a in A)
# Householder exact realization of arbitrary real-overlap unit vectors
psi=s.Matrix([1,0,0]);u=s.Matrix([s.Rational(3,5),s.Rational(4,5)*I,0]);v=psi-u
H=eye-2*v*adj(v)/(adj(v)*v)[0]
assert s.simplify(adj(H)-H)==s.zeros(d)
assert s.simplify(H*H-eye)==s.zeros(d)
assert s.simplify(H*psi-u)==s.zeros(d,1)
# Q_2(M)=V_3(M) for PSD M, constructive Pauli realization: pairwise correlations.
X=s.Matrix([[0,1],[1,0]]);Y=s.Matrix([[0,-I],[I,0]]);Z=s.diag(1,-1)
paulis=[X,Y,Z]
us=[(s.Integer(1),s.Integer(0),s.Integer(0)),
    (s.Integer(0),s.Integer(1),s.Integer(0)),
    (s.Integer(0),s.Integer(0),s.Integer(1)),
    (s.Rational(3,5),0,s.Rational(4,5))]
AA=[sum((ui[t]*paulis[t] for t in range(3)),s.zeros(2)) for ui in us]
for i in range(len(AA)):
 for j in range(len(AA)):
  assert s.simplify(s.trace(AA[i]*AA[j])/2-sum(us[i][t]*us[j][t] for t in range(3)))==0
# Rigorous lower margins at representative n: V10 is the all-n proof.
from importlib.util import spec_from_file_location, module_from_spec
spec=spec_from_file_location('v10',str(Path(__file__).resolve().parent/'deps'/'verify_v10.py'));v10=module_from_spec(spec);spec.loader.exec_module(v10)
v10.validate()
for n in (20,21,28,31,32,38,61,62,100,190,500):
 if n<=37:t=v10.SMALL[n]
 else:
  m,rem=divmod(n,31)
  t=v10.inflate(m,rem)
 w=v10.W(t)
 diff=Fraction(w,1)-Fraction(n*(48*n-35)**2,2450)
 assert diff>=Fraction(15,49)
 print(f'D{n}: classical witness={w}, rank5 upper={float(w-diff):.6f}, margin>={float(diff):.6f}')
print('PASS exact Schmidt commutator-defect identity')
print('PASS Hermitian-Householder rank (2d-1) geometry')
print('PASS Pauli 3-vector Gram construction')
print('PASS representative D_n margins, together with separate infinite V10 certificate')
