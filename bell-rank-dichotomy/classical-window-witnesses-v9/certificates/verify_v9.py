#!/usr/bin/env python3
"""V9 finite-window rank-five no-go certificate.

Checks each signed rank permutation and its actual deterministic one-bit score.
Uses only standard-library integer arithmetic. The upper bound and n>=190
analytic theorem are proved in V8_stability_and_general_state.tex.
"""
from fractions import Fraction
from pathlib import Path
import json

base=Path(__file__).resolve().parent
DATA=json.loads((base/'classical_D20_D189.json').read_text())


def W(t):
    n=len(t)
    return sum(max(i+j,abs(t[i]+t[j])) + max(j-i,abs(t[i]-t[j]))
               for i in range(n) for j in range(i+1,n))

def run():
    assert len(DATA)==170 and set(map(int, DATA))==set(range(20,190))
    margins=[]
    for n in range(20,190):
        w=DATA[str(n)]
        t=w['strategy']
        assert len(t)==n, f'length failed {n}'
        assert sorted(abs(z) for z in t)==list(range(n)), f'permutation failed {n}'
        score=W(t)
        assert score==w['score'], f'score failed {n}'
        # Q_{n,5} <= n(48n-35)^2/2450, an exact rational.
        margin_integer=2450*score - n*(48*n-35)**2
        assert margin_integer>0,(n,margin_integer)
        margins.append((Fraction(margin_integer,2450),n,score))
    minimum=min(margins)
    print(f'PASS n=20..189: 170 independently checked deterministic one-bit strategies')
    print(f'PASS smallest excess over 5D global bound: n={minimum[1]}, '
          f'excess = {minimum[0]} = {float(minimum[0]):.9f}')
    print('For n>=190 apply the analytic V8 5D bound versus the spherical classical construction.')
    print('For existence of rank-six violation use the V7 rank-six certificate in this directory.')

if __name__=='__main__': run()
