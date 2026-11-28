#!/usr/bin/env python3
"""Executable exact E7 diagonal-perfect correlation simulator.
For beta <=2/3 uses shared randomness and ZERO communication bits.
For 2/3<beta<=125/126 uses shared randomness and ONE Alice->Bob bit.
Runs in pure Python. 'Exact' refers to the probability law, not finite-sample frequencies.
Choose rational beta with Fraction, e.g. '125/126'.
"""
from collections import deque
from fractions import Fraction as F
from itertools import combinations
import json,random
from pathlib import Path
HERE=Path(__file__).parent
A=json.loads((HERE/'strategy_A.json').read_text())['strategy']
BETA0=F(2,3);BETA1=F(125,126)
R=[]
for i,j in combinations(range(8),2):R.append(tuple(2*((k==j)-(k==i)) for k in range(8)))
for tri in combinations(range(7),3):
    pos=set(tri)|{7};R.append(tuple(1 if k in pos else -1 for k in range(8)))
DOT=lambda a,b:sum(x*y for x,y in zip(a,b))
line=lambda x:min(x,tuple(-z for z in x))
ri={line(r):i for i,r in enumerate(R)}

def reflection(idx):
    alpha=R[idx];p=[];s=[]
    for r in R:
        d=DOT(r,alpha);assert d%4==0
        q=tuple(x-d//4*y for x,y in zip(r,alpha))
        j=ri[line(q)];p.append(j);s.append(1 if q==R[j] else -1)
    return tuple(p),tuple(s)

def compose(g,h):
    """First apply h, then g."""
    p,s=g;q,t=h
    return tuple(p[q[i]] for i in range(63)),tuple(t[i]*s[q[i]] for i in range(63))

def build_group_factors():
    # H = root stabilizer D6, exact order 23040.
    gens=[reflection(t) for t in [13,14,15,16,17,28]]
    assert all(p[0]==0 and s[0]==1 for p,s in gens)
    idp=bytes(range(63)); ids=bytes(63)
    elements={idp:ids};queue=deque([idp])
    while queue:
        p=queue.popleft();s=elements[p]
        for gp,gs in gens:
            q=bytes(gp[p[i]] for i in range(63))
            t=bytes(s[i]^int(gs[p[i]]==-1) for i in range(63))
            if q not in elements:elements[q]=t;queue.append(q)
            else:assert elements[q]==t
    assert len(elements)==23040
    H=list(elements.items())
    # Obtain 63 coset representatives of the projective Weyl group.
    rg=[reflection(i) for i in range(63)]
    ident=(tuple(range(63)),tuple([1]*63))
    reps={0:ident};queue=deque([ident])
    while queue and len(reps)<63:
        w=queue.popleft()
        for g in rg:
            t=compose(g,w);k=t[0][0]
            if k not in reps:reps[k]=t;queue.append(t)
    assert len(reps)==63
    return [reps[k] for k in range(63)],H

class Simulator:
    def __init__(self,beta='125/126',seed=None):
        self.beta=F(beta)
        if not (0<=self.beta<=BETA1):raise ValueError('One-bit model proven only for 0<=beta<=125/126')
        self.rng=random.Random(seed)
        self.cosets,self.stabilizer=build_group_factors()
    def shared_randomness(self):
        beta=self.beta
        if beta<=BETA0:
            label='L' if self.rng.randrange((beta/BETA0).denominator)<(beta/BETA0).numerator else 'I'
        else:
            w=(beta-BETA0)/(BETA1-BETA0)
            label='A' if self.rng.randrange(w.denominator)<w.numerator else 'L'
        flip=self.rng.choice((-1,1))
        if label=='I':return label,[self.rng.choice((-1,1)) for _ in range(63)],flip
        # Choose uniform projective Weyl element as one of 63 cosets times H.
        p0,s0=self.cosets[self.rng.randrange(63)]
        hp,hs=self.stabilizer[self.rng.randrange(23040)]
        p=tuple(p0[hp[i]] for i in range(63))
        signs=tuple(s0[hp[i]]*(-1 if hs[i] else 1) for i in range(63))
        return label,(p,signs),flip
    def alice(self,shared,i):
        label,data,flip=shared
        if label=='I':return flip*data[i],0
        p,signs=data
        if label=='L':return flip*signs[i],0
        k=p[i];return flip*signs[i]*A['alice'][k],A['msg'][k]
    def bob(self,shared,j,bit):
        label,data,flip=shared
        if label=='I':return flip*data[j]
        p,signs=data
        if label=='L':return flip*signs[j]
        return flip*signs[j]*A['bob'][bit][p[j]]

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--beta',default='125/126')
    parser.add_argument('--shots',type=int,default=5000)
    args=parser.parse_args()
    sim=Simulator(beta=args.beta,seed=20261128)
    for i,j in [(0,0),(0,1),(1,7),(12,22)]:
        total=0;ma=mb=0
        for _ in range(args.shots):
            z=sim.shared_randomness();a,m=sim.alice(z,i);b=sim.bob(z,j,m)
            total+=a*b;ma+=a;mb+=b
        target=F(1) if i==j else sim.beta*F(DOT(R[i],R[j]),8)
        print(f'i={i},j={j}: sample={total/args.shots:.4f}, exact target={float(target):.6f}, marginals={ma/args.shots:+.3f},{mb/args.shots:+.3f}')
    print('communication bits:',int(sim.beta>BETA0),'(0-bit branch only at/below 2/3)')
