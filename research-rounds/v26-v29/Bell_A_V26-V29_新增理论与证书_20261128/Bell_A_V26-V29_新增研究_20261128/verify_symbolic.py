#!/usr/bin/env python3
"""Symbolic companion (requires SymPy): proves A_n identity as rational functions.
The primary finite certificates require only Python standard library.
"""
import sympy as S
N,z,t=S.symbols('N z t',positive=True,integer=True)
F=z*(2*N-z-1)/(N*(N-1))
M=S.factor((N-1)-S.summation(F**3,(z,0,N-2)))
closed=S.factor((N+1)*(57*N**4-147*N**3+120*N**2-42*N+8)/(105*N**2*(N-1)**2))
assert S.simplify(M-closed)==0
factor=S.factor(M-N/2)
assert factor==(N-2)*(3*N-2)*(3*N**3+18*N**2-9*N+4)/(210*N**2*(N-1)**2)
y=S.symbols('y',real=True)
Ffirst=y-y**2/S.Integer(4)
Fsecond=1-(2-y)**2/S.Integer(4)
expected=S.integrate(1-Ffirst**3,(y,0,1))+S.integrate(1-Fsecond**3,(y,1,2))
assert expected==S.Rational(38,35)
print('PASS symbolic Faulhaber: Emax_A_N =',closed)
print('PASS strict positivity factor Emax_A_N - N/2 =',factor)
print('PASS continuous signed 3-message D probability integral =',expected)
