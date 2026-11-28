#!/usr/bin/env python3
"""Symbolic checks of V37/V38 radial integrals and exact gap identities.
Pure math proof (Spin(5) canonical form) is in V38_PROOF.md.
"""
import sympy as s
h,y=s.symbols('h y',positive=True)
A=1+h*h

def exp_reduce(expr,large=False):
    # fractional powers evaluated at y=(1±h)^2 generate |1-h|
    expr=s.expand(expr)
    expr=expr.subs(s.Abs(h-1),h-1 if large else 1-h)
    expr=expr.subs(s.Abs(1-h),h-1 if large else 1-h)
    return s.factor(s.cancel(expr))

# u is uniform on S^4, z=u_1 has density (3/4)(1-z^2).
# Change variable y=1+h^2-2hz; integrate sqrt(y) / sqrt(y) exactly.

def integrate_radial(power):
    integrand=(1-(A-y)**2/(4*h*h))*y**power
    primitive=s.integrate(s.expand(integrand),y)
    return s.Rational(3,8)/h*(primitive.subs(y,(h+1)**2)-primitive.subs(y,(h-1)**2))

vec=integrate_radial(s.Rational(1,2))
rec=integrate_radial(s.Rational(-1,2))

def integrate_biv():
    # q is distributed on [0,1] with density 3q^2; average of two signs
    # y=1+h^2+2hq; the angular symmetrization becomes (3/2) ∫_{-1}^1 q² sqrt(...) dq
    primitive=s.integrate(s.expand((y-A)**2*s.sqrt(y)),y)
    return s.Rational(3,16)/h**3*(primitive.subs(y,(h+1)**2)-primitive.subs(y,(h-1)**2))
biv=integrate_biv()

Vsmall=1+s.Rational(2,5)*h*h-h**4/35
Vlarge=h+s.Rational(2,5)/h-s.Rational(1,35)/h**3
Rsmall=1-h*h/5
Rlarge=1/h-1/(5*h**3)
Wsmall=1+h*h/5+2*h**4/35
Wlarge=h+1/(5*h)+2/(35*h**3)
for tag,formula,sm,lg in [('V: mean Euclidean chord',vec,Vsmall,Vlarge),
                           ('R: mean inverse chord',rec,Rsmall,Rlarge),
                           ('W: mean bivector trace distance',biv,Wsmall,Wlarge)]:
    assert exp_reduce(formula-sm)==0,(tag,'small',exp_reduce(formula-sm))
    assert exp_reduce(formula-lg,True)==0,(tag,'large',exp_reduce(formula-lg,True))
    print('PASS exact radial integrals:',tag)

Q=(36+12*h*h)/35
Dsmall=s.factor(Q-Vsmall)
Dlarge=s.factor(Q-Vlarge)
assert Dsmall==(h-1)**2*(h+1)**2/35
assert Dlarge==(h-1)**2*(12*h**3-11*h**2+2*h+1)/(35*h**3)
assert s.simplify((Vsmall-Wsmall)-h*h*(7-3*h*h)/35)==0
assert s.simplify((Vlarge-Wlarge)-(7*h*h-3)/(35*h**3))==0
print('PASS positive tangent gap, plus non-Clifford flat penalty')
print('PASS exact formulas and strict saturation conditions')
