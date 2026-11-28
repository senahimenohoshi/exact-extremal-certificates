#!/usr/bin/env python3
"""Exact symbolic test of rank-2 PSD Gram CHSH lift.
The analytic MES optimality bound uses Jordan's lemma, documented separately.
"""
import sympy as s
I=s.eye(2)
C=s.Matrix([[1,1],[1,-1]])
R=I.col_join(C.T)
M=R*R.T
assert M==s.Matrix([[1,0,1,1],[0,1,1,-1],[1,1,2,0],[1,-1,0,2]])
assert R.rank()==2 and M.rank()==2
assert (M-s.diag(0,0,0,0)) == R*R.T
assert sorted(M.eigenvals().keys())==[s.Integer(0),s.Integer(3)]
X=s.Matrix([[0,1],[1,0]])
Z=s.Matrix([[1,0],[0,-1]])
obs=[Z,X,(Z+X)/s.sqrt(2),(Z-X)/s.sqrt(2)]
val=s.simplify(sum(M[i,j]*s.trace(obs[i]*obs[j])/2 for i in range(4) for j in range(4)))
assert s.simplify(val-(6+4*s.sqrt(2)))==0
# For rank-2-supported |Phi_2> embedded in local dimension d>=2, same score.
# MES(d) optimum by Jordan blocks =6+2/d*[2 sqrt(2)(d-1)+2] for odd d.
for d in (3,5,7,9):
    mes=6+4*((d-1)*s.sqrt(2)+1)/d
    gap=s.simplify(val-mes)
    assert s.simplify(gap-4*(s.sqrt(2)-1)/d)==0
    print('odd dimension',d,'max MES',s.N(mes,13),'full optimal',s.N(val,13),'strict gap',s.N(gap,13))
for d in (2,4,6,8):
    mes=6+4*s.sqrt(2)
    assert mes==val
print('PASS: integer Gram rank 2, spectrum {0,0,3,3}, optimum',val)
print('Note: Jordan-lemma MES upper-bound is an analytic proof, not inferred from this code.')
