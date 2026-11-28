#!/usr/bin/env python3
"""Independent checks for V84-V86: exact rational Walsh counts and asymptotics.
No floating-point decisions in the finite-field distribution and moment tests.
"""
from fractions import Fraction as F
from math import isqrt, comb
import mpmath as mp
from sympy import symbols, sqrt, simplify, series

# Irreducible binary-field polynomials for odd r (r=3,5,7)
POLY = {3: 0x0b, 5: 0x25, 7: 0x83}

def mul(x, y, r):
    q = 1 << r
    p = POLY[r]
    z = 0
    while y:
        if y & 1: z ^= x
        x <<= 1
        if x & q: x ^= p
        y >>= 1
    return z & (q-1)

def cube(x,r):
    return mul(mul(x,x,r),x,r)

def fwht(a):
    a = list(a)
    n=len(a)
    s=1
    while s<n:
        for i in range(0,n,2*s):
            for j in range(s):
                x,y=a[i+j],a[i+j+s]
                a[i+j]=x+y; a[i+j+s]=x-y
        s*=2
    return a

def test_gold(r):
    q=1<<r
    N=q*q
    a=[0]*N
    for x in range(q):
        a[x+(cube(x,r)<<r)] = 1
    W=fwht(a)
    assert W[0]==q
    # a is the low r bits, b is the high r bits.
    for aa in range(q):
        vals=[W[aa+q*b] for b in range(q)]
        if aa==0:
            assert vals[0]==q
            assert all(v==0 for v in vals[1:])
        else:
            assert vals[0]==0
            assert sum(v*v==2*q for v in vals)==q//2
            assert all(v*v in (0,2*q) for v in vals)
    # Compare exact histograms of squared overlaps for R=A x F_q.
    for m in [1,2,3,q//2,q]:
        if m>q:continue
        subset=range(m)
        cnt={F(0):0,F(2,q):0,F(1):0}
        for aa in subset:
            for ap in subset:
                da=aa^ap
                for bb in range(q):
                    z=F(W[da+q*bb]**2,q*q)
                    assert z in cnt
                    cnt[z]+=1
        total=m*m*q
        assert cnt[F(1)] ==m
        assert cnt[F(2,q)] ==m*(m-1)*q//2
        assert sum(cnt.values())==total
        # All moments: M_l=1/(mq)+(1-1/m)/2*(2/q)^l.
        for ell in range(1,6):
            moment=sum((z**ell)*F(c,total) for z,c in cnt.items())
            predicted=F(1,m*q)+F(m-1,2*m)*F(2,q)**ell
            assert moment==predicted
    print(f'PASS exact Gold three-level law q={q}, all a slices, m=1,2,3,q/2,q, moments 1..5')


def test_asymptotic_expansions():
    z,k = symbols('z k', positive=True)
    f = sqrt(1+sqrt(1-z))/sqrt(2)
    c=simplify(series(f,z,0,4).removeO())
    assert simplify(c-(1-z/8-5*z**2/128-21*z**3/1024))==0
    # Independent series algebra from exact Haar spherical moments.
    t = symbols('t', positive=True)
    S1=t
    S2=3*t**2/(1+2*t)
    S3=15*t**3/((1+2*t)*(1+4*t))
    ek=simplify(series(1-S1/8-S2*5/128-S3*21/1024,t,0,4).removeO())
    assert simplify(ek-(1-t/8-15*t**2/128-75*t**3/1024))==0
    Bd=simplify(series(1-1/(8*(1/t+1))-15/(128*(1/t+1)*(1/t+3)),t,0,4).removeO())
    assert simplify(Bd-(1-t/8+t*t/128+11*t**3/32))==0
    assert simplify(Bd-ek-(t*t/8+427*t**3/1024))==0
    print('PASS exact Taylor coefficients: f, e_k and B_(k+1)-e_k up through k^-3')


def test_V84_budget():
    mp.mp.dps=65
    sqrt2=mp.sqrt(2)
    A=sqrt2/8;B=5*sqrt2/128;H=107*sqrt2/128-1
    # Exact eigenvalue moment expressions for a weighted 3D configuration.
    vs=[[mp.mpf(1),0,0],[0,mp.mpf(1),0],
        [0,0,mp.mpf(1)], [mp.mpf(3)/5,mp.mpf(4)/5,0]]
    ps=[mp.mpf(1)/10,mp.mpf(2)/10,mp.mpf(3)/10,mp.mpf(4)/10]
    d=3;N=len(ps)
    inner=lambda u,v:sum(a*b for a,b in zip(u,v))
    z=[[inner(u,v)**2 for v in vs] for u in vs]
    m2=sum(ps[i]*ps[j]*z[i][j] for i in range(N) for j in range(N))
    m4=sum(ps[i]*ps[j]*z[i][j]**2 for i in range(N) for j in range(N))
    f=lambda zz:mp.sqrt(1+mp.sqrt(1-zz))
    p2=lambda zz:sqrt2-A*zz-B*zz*zz
    En=sum(ps[i]*ps[j]*f(z[i][j]) for i in range(N) for j in range(N))
    R=sum(ps[i]*ps[j]*(p2(z[i][j])-f(z[i][j])) for i in range(N) for j in range(N) if i!=j)
    D2=m2-1/mp.mpf(d)
    D4=m4-3/(mp.mpf(d)*(d+2))
    wp=sum(p*p for p in ps)-mp.mpf(1)/N
    Bd=sqrt2-A/d-3*B/(d*(d+2))
    lhs=Bd-En
    rhs=A*D2+B*D4+H*(mp.mpf(1)/N+wp)+R
    assert abs(lhs-rhs)<mp.mpf('1e-55')
    assert D2>0 and D4>0 and R>0 and wp>0
    print('PASS V84 exact stability budget against independent 65-digit weighted frame')


def test_Nfinite():
    mp.mp.dps=100
    rt=mp.sqrt(2);A=rt/8;H=107*rt/128-1
    c0=H/A
    for k in [40,100,500,2000]:
        d=k+1
        Bd=rt-A/d-(5*rt/128)*3/(d*(d+2))
        ek=2**(k-1)*mp.gamma(mp.mpf(k)/2)**2/(mp.sqrt(mp.pi)*mp.gamma(mp.mpf(k)-mp.mpf('0.5')))
        t=H/(Bd-ek)
        err=(t-c0*k*k)/k
        print(f'k={k:<5} lower_threshold/k^2={float(t/k**2):.12f} finite_linear_correction={float(err):.10f}')
    c1=-mp.mpf(427)/128*c0
    print('PREDICTED finite linear correction =',mp.nstr(c1,25))

if __name__=='__main__':
    for r in [3,5,7]:test_gold(r)
    test_asymptotic_expansions()
    test_V84_budget()
    test_Nfinite()
    print('ALL V84-V86 INDEPENDENT CHECKS PASSED')
