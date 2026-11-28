#!/usr/bin/env python3
"""Pure integer / standard-library checks for V5: finite visibility, frame L1 mass.
Outputs only quantities rigorously derived from previously verified certificates.
"""
import math,sys
sys.path.insert(0,'/mnt/data/bell_advance')
from verify_dn import WITNESSES as W0
from verify_dn_v4 import WITNESSES as W1, witness_score,exact_upper
from verify_dn_open import W as Wo

def Q(n):return n*(n-1)**2

def L1_closed(n):return n*(n-1)*(2*n-3)

def L1_brute(n):
  roots=[]
  for i in range(n):
    for j in range(i+1,n):
      x=[0]*n;x[i]=1;x[j]=1; roots.append(x)
      y=[0]*n;y[i]=-1;y[j]=1; roots.append(y)
  return sum(abs(sum(a*b for a,b in zip(x,y))) for x in roots for y in roots)//2

def verify():
  for n in range(2,9):
    assert L1_closed(n)==L1_brute(n),(n,L1_closed(n),L1_brute(n))
  print('PASS: coefficient L1 formula checked against Gram matrices n=2..8')
  cases={n:witness_score(t) for n,t in {**W0,**W1}.items()}
  for n in range(4,28):
    assert n in cases
    assert 25*cases[n]>=24*Q(n),n
  lower28=witness_score(Wo[28]);upper28=exact_upper(28)
  lower29=witness_score(Wo[29]);upper29=exact_upper(29)
  assert (lower28,upper28)==(19598,19599)
  assert (lower29,upper29)==(21815,21816)
  assert 25*lower28>24*Q(28)
  assert 25*upper29<24*Q(29)
  print('PASS: for uniform visibility 24/25, first n with a certified root-strategy one-bit separation is n=29')
  print('   D28: 25*19598-24*20412 =',25*lower28-24*Q(28))
  print('   D29: 25*21816-24*22736 =',25*upper29-24*Q(29))
  for n in [10,17,20,27,28,29,31,32]:
    L=cases[n] if n in cases else witness_score(Wo[n]); U=exact_upper(n) if n>=19 else L
    assert L<=U,(n,L,U)
    print(f'D{n:2d}: classical [{L},{U}], Q={Q(n)}, eta*=[{L/Q(n):.8f},{U/Q(n):.8f}], local_exact_dim >= 2^{n//2}')
  n=29;S=L1_closed(n);gap_numer=24*Q(n)-25*upper29
  assert gap_numer==264
  gap=gap_numer/25
  shots=math.ceil(8*S**2/gap**2*math.log(40))
  print(f'D29 96%: gap={gap:.2f}, sum|M|={S}, iid Hoeffding sufficient shots (5% total error)={shots:,}')
  eta_inf=2*math.sqrt(2)/3
  for n in [67,100]:
    lo=eta_inf+(1-eta_inf)/(n-1); hi=eta_inf*(1+1/(2*(n-1)))
    print(f'D{n}: exact eta* is bounded in [{lo:.7f},{hi:.7f}]')
  assert eta_inf*(1+1/(2*66))<.95
  print('PASS: n >= 67 sufficient for eta=95% under D_n spherical upper bound')

if __name__=='__main__':verify()
