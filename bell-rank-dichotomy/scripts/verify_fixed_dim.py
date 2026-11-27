#!/usr/bin/env python3
"""RIGOROUS integer-only certified lower bound for 8-dimensional Clifford strategy.
Every pair (i<j) has two normalized 7-vectors from k_i +- k_j.
Their Bell score is ||R^T U||_F^2 with unit-length D_n roots R.
The reciprocal sqrt is approximated FROM BELOW by integer q=floor(P/sqrt(L)),
with explicit global norm error, allowing strict score > classical L
using integer arithmetic alone.
"""
import json, math, sys
from pathlib import Path
P=10**18
L_EXACT={13:1837,14:2315,15:2870,16:3506,17:4230,18:5047,19:5964,20:6985}

def check(path):
    w=json.loads(Path(path).read_text())
    n=w['n']; k=w['rank']; X=w['integer_columns']
    assert k==7 and len(X)==n and all(len(row)==7 for row in X)
    assert all(isinstance(a,int) for row in X for a in row)
    T=[[0]*k for i in range(n)]
    maxL=0
    for i in range(n):
        for j in range(i+1,n):
            vp=[X[i][a]+X[j][a] for a in range(k)]
            vm=[X[i][a]-X[j][a] for a in range(k)]
            lp=sum(z*z for z in vp);lm=sum(z*z for z in vm)
            assert lp>0 and lm>0
            maxL=max(maxL,lp,lm)
            # isqrt(floor(P^2/l)) == floor(P/sqrt(l)), exact integer floor
            qp=math.isqrt((P*P)//lp)
            qm=math.isqrt((P*P)//lm)
            for a in range(k):
                rp=qp*vp[a]; rm=qm*vm[a]
                T[i][a]+=rp+rm
                T[j][a]+=rp-rm
    norm2=sum(x*x for row in T for x in row)
    m=n*(n-1)
    Q=n*(n-1)**2
    bmax=math.isqrt(maxL)+1
    # B_actual >= norm2/(2P^2) - 2Q*bmax/P
    margin_num=norm2-4*Q*bmax*P-2*L_EXACT[n]*P*P
    assert margin_num>0, f'No certified Bell violation, margin numerator = {margin_num}'
    approx_score=norm2/(2*P*P)
    lower_bound=(norm2-4*Q*bmax*P)/(2*P*P)
    print(f'PASS: D_{n}, rank 7, d=8, classical exact L={L_EXACT[n]}, '
          f'Bell score >= {lower_bound:.10f} > L; margin >= {lower_bound-L_EXACT[n]:.10f}; '
          f'{m} settings per party; max sqrt-length < {bmax}')
    return lower_bound

if __name__=='__main__':
    files=sys.argv[1:]
    if not files:
        cert_dir=Path(__file__).resolve().parent.parent/'certificates'
        files=sorted(map(str,cert_dir.glob('witness_D*_d8.json')))
    for fn in files:check(fn)
