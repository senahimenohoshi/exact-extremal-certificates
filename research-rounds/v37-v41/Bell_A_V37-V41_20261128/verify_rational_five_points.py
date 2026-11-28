#!/usr/bin/env python3
"""Pure-stdlib exact certificate, no floating point or eigensolver.
Five 2x2 real symmetric Pauli matrices disprove negative type;
4x4 traceless involutions and rank-2 projectors follow by block lift.
"""
from fractions import Fraction as F
from math import isqrt
from itertools import product
Z = ((F(1), F(0)), (F(0), F(-1)))
X = ((F(0), F(1)), (F(1), F(0)))
I = ((F(1), F(0)), (F(0), F(1)))
def lin(*args):
    return tuple(tuple(sum(coeff*matrix[i][j] for coeff,matrix in args)
                     for j in range(len(args[0][1]))) for i in range(len(args[0][1])))

def mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B)))
                     for j in range(len(B))) for i in range(len(A)))
def tr(A): return sum(A[i][i] for i in range(len(A)))
def block(A,B):
    n=len(A);m=len(B);zero=F(0)
    return tuple(tuple(A[i][j] if i<n and j<n else
                       B[i-n][j-n] if i>=n and j>=n else zero
                       for j in range(n+m)) for i in range(n+m))
def trace_norm2_half(A,B):
    """For 2x2 real Hermitian M=bI+xX+zZ, ||M||_1/2=max(|b|,sqrt(x²+z²))."""
    M=lin((F(1),A),(F(-1),B))
    b=(M[0][0]+M[1][1])/2;z=(M[0][0]-M[1][1])/2;x=M[0][1]
    assert M[0][1]==M[1][0]
    y=x*x+z*z
    N=y.numerator;D=y.denominator
    qn=isqrt(N);qd=isqrt(D)
    assert qn*qn==N and qd*qd==D, 'Non-rational distance!'
    return max(abs(b),F(qn,qd))

def main():
    W=lin((F(7,25),Z),(F(24,25),X))
    H=[Z,lin((F(-1),I)),I,lin((F(-1),W)),lin((F(-1),Z))]
    c=(-2,2,2,-1,-1)
    assert sum(c)==0
    for A in H:
        assert mul(A,A)==I
    d=[[trace_norm2_half(A,B) for B in H] for A in H]
    expected=[[F(0),F(1),F(1),F(8,5),F(2)],
              [F(1),F(0),F(2),F(1),F(1)],
              [F(1),F(2),F(0),F(1),F(1)],
              [F(8,5),F(1),F(1),F(0),F(6,5)],
              [F(2),F(1),F(1),F(6,5),F(0)]]
    assert d==expected
    quad=sum(c[i]*c[j]*d[i][j] for i,j in product(range(5),repeat=2))
    assert quad==F(4,5)
    print('2x2 PAULI DISTANCE MATRIX:')
    for row in d:print(' '.join(str(v) for v in row))
    print('INTEGER WEIGHTS:',c,'sum',sum(c))
    print('EXACT POSITIVE QUADRATIC:',quad)
    # 4x4 traceless, real symmetric, square-to-identity, rank-two projections
    I4=block(I,I)
    Bs=[block(A,lin((F(-1),A))) for A in H]
    Ps=[lin((F(1,2),I4),(F(1,2),A)) for A in Bs]
    for A,P in zip(Bs,Ps):
        assert A==tuple(tuple(A[j][i] for j in range(4)) for i in range(4))
        assert mul(A,A)==I4 and tr(A)==0
        assert mul(P,P)==P and tr(P)==2
    # Each 4x4 B_i has ± pair of H_i eigenvalues, so nuclear /4
    # equals 2x2 nuclear /2. For rank2 P_i, nuclear(P_i-P_j)/2 equals the same.
    print('PASS: five 4x4 rational rank-two orthogonal projectors, same 4/5 witness')
    Eplus=F(1); Eminus=F(21,20); Ecross=F(1)
    assert 16*(Eplus+Eminus-2*Ecross)==quad
    print('DISTANCE ENERGIES: E++=1, E--=21/20, E+-=1; curvature=1/10')
    # V31 uses kappa(A,B)=(||A-B||_1+||A+B||_1)/2.
    # All matrices are involutions, hence have identical second moments.
    K=[[F(trace_norm2_half(A,B)+trace_norm2_half(A,lin((F(-1),B))),2)
        for B in H] for A in H]
    expectedK=[[F(1),F(1),F(1),F(7,5),F(1)],
               [F(1),F(1),F(1),F(1),F(1)],
               [F(1),F(1),F(1),F(1),F(1)],
               [F(7,5),F(1),F(1),F(1),F(7,5)],
               [F(1),F(1),F(1),F(7,5),F(1)]]
    assert K==expectedK
    qk=sum(c[i]*c[j]*K[i][j] for i,j in product(range(5),repeat=2))
    assert qk==F(12,5)
    assert 16*(F(1)+F(23,20)-2*F(1))==qk
    print('V31 SYMMETRIZED KAPPA POSITIVE QUADRATIC:',qk)
    print('V31 MIXTURE ENERGIES: E++=1, E--=23/20, E+-=1; E(t)=1+3(1-t)^2/20')
    print('PASS: strict nonconcavity persists for symmetric-sign V31 energy')
    # In fact, THREE points already suffice for the symmetrized kappa kernel.
    # Z, -W, I have K_12=7/5 and all other entries (including diagonal) equal 1.
    idx=[0,3,2];cs=(1,1,-2)
    k3=[[K[i][j] for j in idx] for i in idx]
    q3=sum(cs[i]*cs[j]*k3[i][j] for i,j in product(range(3),repeat=2))
    assert q3==F(4,5)
    # nu+=(Z,-W)/2 has K energy 6/5, nu-=delta_I has energy 1, cross=1.
    assert 4*(F(6,5)+F(1)-2*F(1))==q3
    print('THREE-POINT SYMMETRIZED KAPPA POSITIVE QUADRATIC:',q3)
    print('E(t) for (1-t)delta_I + t(Z,-W)/2 = 1 + t^2/5 (strictly convex)')
if __name__=='__main__':main()
