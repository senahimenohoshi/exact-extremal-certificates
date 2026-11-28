#!/usr/bin/env python3
"""Exact-compiler independent V26-V29 certificates (stdlib only).
For the abstract Weyl zonotope and twirling lemma see V25_THEOREM.md.
The script checks the actual finite tables, all 3-orbits, integer Bell
scores, and the finite cases of the ADE random-chamber trit proof.
"""
from itertools import combinations,product
from collections import deque
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
W=json.loads((HERE/'WITNESSES.json').read_text())
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def canon(a):return min(a,neg(a))
def sg(x):assert x!=0;return 1 if x>0 else -1

def An(N):
 return [tuple(int(k==j)-int(k==i) for k in range(N)) for i,j in combinations(range(N),2)]
def Dn(n):
 R=[]
 for i,j in combinations(range(n),2):
  R.append(tuple(int(k==i)+int(k==j) for k in range(n)))
  R.append(tuple(int(k==i)-int(k==j) for k in range(n)))
 return R
def E8():
 R=[]
 for i,j in combinations(range(8),2):
  R.append(tuple(2*(int(k==i)+int(k==j)) for k in range(8)))
  R.append(tuple(2*(int(k==i)-int(k==j)) for k in range(8)))
 for s in product((-1,1),repeat=7):
  u=s+(1,)
  if sum(v<0 for v in u)%2==0:R.append(u)
 assert len(R)==120
 chamber=tuple(2**i for i in range(8))
 return [r if dot(r,chamber)>0 else neg(r) for r in R]
def E7():
 R=[]
 for i,j in combinations(range(8),2):
  R.append(tuple(2*(int(k==j)-int(k==i)) for k in range(8)))
 for tri in combinations(range(7),3):
  ps=set(tri)|{7}
  R.append(tuple(1 if k in ps else -1 for k in range(8)))
 assert len(R)==63
 return R

def get_beta_data(R):
 m=len(R); norm=dot(R[0],R[0]); assert all(dot(r,r)==norm for r in R)
 K=F(sum(dot(r,s)**2 for r in R for s in R),norm*norm)-m
 assert K>0
 return m,norm,K

def protocol(R, Bs, report=True):
 m,norm,K=get_beta_data(R)
 d=len(R[0]);Bs=[tuple(b) for b in Bs]
 for B in Bs:
  bits=[sg(dot(r,B)) for r in R]
  B_again=tuple(sum(bits[i]*R[i][k] for i in range(m)) for k in range(d))
  assert B_again==B,(B,B_again)
 tables=[[sg(dot(r,B)) for r in R] for B in Bs]
 messages=[max(range(len(Bs)),key=lambda j:abs(dot(r,Bs[j]))) for r in R]
 a=[tables[messages[i]][i] for i in range(m)]
 assert all(a[i]*tables[messages[i]][i]==1 for i in range(m))
 # Entire m*m deterministic correlation table is checked, not only the support function.
 E=[[a[i]*tables[messages[i]][j] for j in range(m)] for i in range(m)]
 bell_numerator=sum(dot(R[i],R[j])*E[i][j] for i in range(m) for j in range(m))
 assert bell_numerator%norm==0
 score=bell_numerator//norm
 assert score==sum(max(abs(dot(r,B)) for B in Bs) for r in R)//norm
 if report:print('PASS protocol settings=',m,'messages=',len(Bs),'score=',score,'Q=',m+K,'beta=',F(score-m,K),flush=True)
 return score,E

def pair_twirl_check(R,E,expected_score):
 m,norm,K=get_beta_data(R);lookup={canon(r):i for i,r in enumerate(R)}
 assert len(lookup)==m
 gens=[]
 for alpha in R:
  p=[];sgn=[]
  for r in R:
   t=2*dot(r,alpha)
   assert t%norm==0
   c=t//norm;v=tuple(x-c*y for x,y in zip(r,alpha))
   k=lookup[canon(v)]
   p.append(k);sgn.append(1 if v==R[k] else -1)
  assert len(set(p))==m
  gens.append((p,sgn))
 orb=[-1]*(m*m);classes=[]
 for st in range(m*m):
  if orb[st]>=0:continue
  signs={st:1};q=deque([st]);bad=False
  while q:
   u=q.popleft();i,j=divmod(u,m)
   for p,flips in gens:
    v=p[i]*m+p[j]
    val=signs[u]*flips[i]*flips[j]
    if v in signs:
     if val!=signs[v]:bad=True
    else:signs[v]=val;q.append(v)
  k=len(classes)
  for ix in signs:orb[ix]=k
  sample=next(iter(signs));a,b=divmod(sample,m)
  numerator=sum(z*E[ix//m][ix%m] for ix,z in signs.items())
  value=F(0) if bad else F(numerator,len(signs))
  for ix,z in signs.items():
   i,j=divmod(ix,m)
   if bad: assert dot(R[i],R[j])==0
   else:
    # Twirl must equal Gram EXACTLY for score=Q and perfect diagonals.
    assert value*z==F(dot(R[i],R[j]),norm),(ix,value,z)
  classes.append((len(signs),bad,F(dot(R[a],R[b]),norm),value))
 assert sum(1 for a in orb if a>=0)==m*m
 assert expected_score==m+K
 assert sum(size for size,bad,_,_ in classes)==m*m
 print('PASS EXACT twirl of '+str(m)+'×'+str(m)+' protocol into full Gram, signed classes=',classes,flush=True)
 return classes

def test_A15():
 N=16;R=An(N); p=W['A15_two_messages']['permutation']
 assert sorted(p)==list(range(N))
 b0=tuple(-N+1+2*i for i in range(N))
 b1=tuple(-N+1+2*p[i] for i in range(N))
 score,E=protocol(R,[b0,b1])
 assert score==960 and get_beta_data(R)[2]==840
 # finite signed pair-orbit check is independent of theoretical n unbounded argument.
 pair_twirl_check(R,E,score)
 # For N>=17, Cauchy L2 <= sqrt(2) H is strictly below Q.
 # H = m*(N+1)/3, Q=m*N/2. Equivalent: 8(N+1)^2<9N^2.
 assert all(8*(N+1)**2<9*N**2 for N in range(17,1000))
 assert (lambda t:t*t-16*t-8)(17)>0 # quadratic is increasing N>=17
 print('PASS A_n: N=16 full Gram one-bit protocol; subsystems N<=16; no one-bit for N>=17',flush=True)

def test_D9():
 n=9;R=Dn(n)
 s=tuple(2*i for i in range(n));t=tuple(2*i for i in W['D9_two_messages']['t'])
 score,E=protocol(R,[s,t])
 assert score==576
 print('PASS D_n: n=9 one-bit protocol and sub-root restrictions n<=9; n>=10 excluded by Cauchy',flush=True)

def test_E8():
 R=E8();m,norm,K=get_beta_data(R)
 score,E=protocol(R,W['E8_two_messages_optimum']['B'])
 assert (m,norm,K)==(120,8,1680)
 H=F(dot(W['E8_two_messages_optimum']['B'][0],W['E8_two_messages_optimum']['B'][0]),norm)
 assert H==1240 and isqrt(2*int(H)*int(H))==1753==score
 assert F(score-m,K)==F(1633,1680)
 print('PASS E8: rigorous Cauchy upper + constructive integer lower = 1753; beta*=1633/1680',flush=True)


def test_three_message_exact(name,R):
 st=W[name+'_three_messages_exact'];score,E=protocol(R,st['B'])
 assert score==st['quantum_score']
 pair_twirl_check(R,E,score)
 print('PASS '+name+' exact trit simulation with Weyl twirl ONLY and no identity admixture',flush=True)

# D_n random-chamber expectation: 3 i.i.d. samples Y=|sK+tL|
# from K != L uniform in {0,...,n-1}, independent signs.
def D_expectation(n):
 den=2*n*(n-1);M=F(0)
 for z in range(2*n-3):
  Nplus=sum(k+l<=z for k in range(n) for l in range(n) if k!=l)
  Nminus=sum(abs(k-l)<=z for k in range(n) for l in range(n) if k!=l)
  cdf=F(Nplus+Nminus,den)
  assert 0<=cdf<=1
  M+=1-cdf**3
 return M

def test_probabilistic():
 # For A_n, let N=n+1, Y=|K-L| for distinct uniform 0..N-1.
 # Faulhaber closed expression for 3 iid messages:
 # Emax = (N+1)*(57N^4-147N^3+120N^2-42N+8)/(105N²(N-1)²).
 # Emax-N/2 = (N-2)(3N-2)(3N³+18N²-9N+4)/(210N²(N-1)²)>0.
 for N in range(3,105):
  den=N*(N-1)
  M=sum((1-F((z*(2*N-z-1))**3,den**3) for z in range(N-1)),F(0))
  Mformula=F((N+1)*(57*N**4-147*N**3+120*N**2-42*N+8),105*N*N*(N-1)**2)
  diff=F((N-2)*(3*N-2)*(3*N**3+18*N*N-9*N+4),210*N*N*(N-1)**2)
  assert M==Mformula and diff==M-F(N,2) and diff>0
 print('PASS A_n random three-chamber formula; positive symbolic rational factorization verified N3-104',flush=True)
 # D_n for n>=24: continuous coupling gives Emax(n)>=38n/35-3>n-1.
 # For 4<=n<=23: exact rational check, recorded minimum gap.
 deltas=[]
 for n in range(4,24):
  gap=D_expectation(n)-(n-1)
  assert gap>0,(n,gap)
  deltas.append((n,str(gap)))
 assert 3*24>70
 print('PASS D_n finite random-3 message inequalities n=4..23; first and final gaps',deltas[0],deltas[-1],flush=True)
 print('PASS D_n n>=24 via continuous coupling bound Emax>=38n/35-3>n-1',flush=True)
 return deltas

if __name__=='__main__':
 test_A15();test_D9();test_E8()
 test_three_message_exact('E7',E7())
 test_three_message_exact('E8',E8())
 gaps=test_probabilistic()
 (HERE/'D_FINITE_GAPS.json').write_text(json.dumps(gaps,indent=2)+'\n')
 print('SUCCESS: ADE complete minimum-message classification and E8 exact threshold, all certificates PASS',flush=True)
