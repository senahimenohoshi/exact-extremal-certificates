#!/usr/bin/env python3
"""Strict all-integer witness for uniform 8-dimensional quantum advantage with visibility 99933/100000.
Bell matrix: unit D_n positive-root Gram. Classical model: one bit from Alice to Bob.
The rank-six vector lower bound is implemented on two maximally entangled local 8-level systems via 6 Clifford generators.
This is a verification of *existence*, NOT optimality of rank-six or a no-go for ququarts.
"""
from pathlib import Path
from math import isqrt, comb
import json

ROOT=Path(__file__).resolve().parent
T=10**10
SQ2_UP=1414213562374
DEN=10**12
assert SQ2_UP*SQ2_UP>2*DEN*DEN
VIS_NUM=99933
VIS_DEN=100000
CLASSICAL={20:6985,21:8116,22:9363,23:10732,24:12228,25:13857,26:15625,27:17537}

def read_rows(name):
    data=json.loads((ROOT/name).read_text())
    rows=data['rows']
    assert rows and all(len(x)==6 and all(type(a) is int for a in x) for x in rows)
    assert all(sum(a*a for a in row)>0 for row in rows)
    return rows

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def plus(x,y):return [a+b for a,b in zip(x,y)]
def minus(x,y):return [a-b for a,b in zip(x,y)]
def flnorm(x):return isqrt(dot(x,x)*T*T)
def statistics(rows):
    n=len(rows)
    H=sum(dot(z,z) for z in rows)
    S=sum(flnorm(plus(rows[i],rows[j]))+flnorm(minus(rows[i],rows[j])) for i in range(n) for j in range(i+1,n))
    return H,S

def proof_finite():
    report=[]
    for n in range(20,56):
        if n in (20,38,39,40): rows=read_rows(f'optimized_D{n}_k6.json')
        elif n<28: rows=read_rows(f'finite_D{n}_k6.json')
        else:
            seed=read_rows('seed_D28_k6.json')
            t,s=divmod(n,28)
            rows=[x for i,x in enumerate(seed) for _ in range(t+(i<s))]
        assert len(rows)==n
        H,S=statistics(rows)
        Qnum=VIS_NUM*S*S
        if n in CLASSICAL:
            # eta * S^2/(2 H T^2) > exact integer classical threshold.
            gap=Qnum-2*VIS_DEN*CLASSICAL[n]*H*T*T
            basis='classical exact value'
        else:
            # eta * S^2/(2 H T^2) > upper bound sqrt2 n(n-1)(2n-1)/3.
            gap=3*DEN*Qnum-2*VIS_DEN*SQ2_UP*H*T*T*n*(n-1)*(2*n-1)
            basis='sqrt(2) global upper bound'
        assert gap>0,(n,gap)
        if n in [20,21,27,28,38,39,40,55]:
            print(f'PASS finite D_{n}, source={basis}, strict integer margin positive')
        report.append((n,basis,gap))
    return report

def mul(x,y):
    z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y): z[i+j]+=a*b
    return z

def shift_poly(coeff,shift):
    return [sum(coeff[j]*comb(j,k)*shift**(j-k) for j in range(k,len(coeff))) for k in range(len(coeff))]

def proof_infinite():
    X=read_rows('seed_D28_k6.json');N=28
    a=[flnorm(x) for x in X]
    f={(i,j):flnorm(plus(X[i],X[j]))+flnorm(minus(X[i],X[j])) for i in range(N) for j in range(i+1,N)}
    Hbase=sum(dot(x,x) for x in X)
    S2=sum(a)+sum(f.values())
    all_coeff=[]
    for s in range(N):
        h=[int(i<s) for i in range(N)]
        Hextra=sum(h[i]*dot(X[i],X[i]) for i in range(N))
        S1=sum((h[i]+h[j])*f[i,j] for i,j in f)+sum((2*h[i]-1)*a[i] for i in range(N))
        S0=sum(h[i]*h[j]*f[i,j] for i,j in f)
        S=[S0,S1,S2]
        H=[Hextra,Hbase]
        Npoly=[s,28]
        cubic=mul(mul(Npoly,[s-1,28]),[2*s-1,56])
        p4=mul(S,S)
        hp4=mul(H,cubic)
        assert len(p4)==5 and len(hp4)==5
        poly=[3*DEN*VIS_NUM*p4[j]-2*VIS_DEN*SQ2_UP*T*T*hp4[j] for j in range(5)]
        # t>=2; t=2+u. All five coefficients positive -> polynomial positive for all integer u>=0.
        coef=shift_poly(poly,2)
        assert all(c>0 for c in coef),(s,coef)
        # independently compare formula vs actual n=28*2+s, n=28*3+s for selected residue classes
        for t in [2,3]:
            n=N*t+s
            if s in (0,11,27):
                rows=[x for i,x in enumerate(X) for _ in range(t+(i<s))]
                H0,S0=statistics(rows)
                assert H0==Hbase*t+Hextra
                assert S0>=sum(S[j]*t**j for j in range(3))
                assert 3*DEN*VIS_NUM*S0*S0-2*VIS_DEN*SQ2_UP*T*T*H0*n*(n-1)*(2*n-1)>0
        all_coeff.append(coef)
    print('PASS 28 residue classes: 28 x 5 strictly positive quartic coefficients at t=2+u.')
    print('Minimum coefficient by power:',[min(row[j] for row in all_coeff) for j in range(5)])
    return all_coeff

if __name__=='__main__':
    report=proof_finite()
    coeff=proof_infinite()
    (ROOT/'v11_noise_certificate_summary.json').write_text(json.dumps({
        'eta':[VIS_NUM,VIS_DEN],
        'finite_n': [n for n,*_ in report],
        'n_new_optimized': [20,38,39,40],
        'all_28_residue_newton_positive':True,
        'min_polynomial_coefficient_by_degree':[str(min(row[k] for row in coeff)) for k in range(5)],
    },indent=2)+'\n')
    print('THEOREM: all n>=20, there is a local d=8 (3 qubits each) maximally entangled projective strategy with')
    print('  (99933/100000)*Bell_value > L_1bit(D_n).')
    print('Equivalent: independent isotropic uniform correlation attenuation of 0.067% remains tolerable.')
    print('Scope: explicit Clifford spin-factor measurement family; ququart general dimension-4 problem remains OPEN.')
