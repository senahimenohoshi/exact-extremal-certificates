#!/usr/bin/env python3
"""Finite-resource audit of the standard D_n root Gram Bell family.
Computes exactly normalized coefficient L1 mass using integer double-root dot products.
Outputs importance-sampling Hoeffding bound (conservative, not an expected shot count).
"""
import math,sys
sys.path.insert(0,'/mnt/data/bell_advance')
from verify_dn_v4 import WITNESSES,witness_score,exact_upper
from verify_dn_open import W as OPEN
# Known valid values from verified external certs (verify_dn.py independent used for <=18)
CERT={n:witness_score(t) for n,t in WITNESSES.items()}
CERT.update({n:witness_score(t) for n,t in OPEN.items()})
from verify_dn import WITNESSES as OLD
CERT.update({n:witness_score(t) for n,t in OLD.items()})

def l1_D(n):
    # Row root has nonzero 2 positions of +/-1; M = dot/2.
    # Pair of root directions: identical pair contributes M=1 on diagonal, 0 on swapped ± root;
    # distinct pairs share one index -> |M|=1/2 each with 2^2 sign choices.
    # Sum over ordered distinct unordered coordinate-pairs sharing one coordinate: n*(n-1)*(n-2),
    # times 4 sign-root combos times 1/2 -> 2*n*(n-1)*(n-2).
    # plus each root's self-M=1 -> m=n*(n-1).
    return n*(n-1)*(2*n-3)

def main():
  print(' n | settings/party | classical range | Q | threshold eta | local Hilbert dim at exact Q | sum_abs_M | sufficient iid shots for 95% ideal')
  for n in [10,17,20,27,28,29,30,31,32,67,100]:
    m=n*(n-1); Q=n*(n-1)**2
    if n in CERT:
      L=CERT[n];U=exact_upper(n) if n>=19 else L
      low,hi=L,U
      eta=f'{L/Q:.6%}' if L==U else f'[{L/Q:.6%},{U/Q:.6%}]'
      S=l1_D(n)
      if low==hi:
       k=math.ceil(8*S*S*math.log(40)/(Q-L)**2) if Q>L else None
      else:
       k=None
      print(f'{n:3d} | {m:6d} | [{low},{hi}] | {Q:6d} | {eta:>21s} | 2^{n//2}={2**(n//2):,} | {S:,} | {k:,}' if k is not None else f'{n:3d} | {m:6d} | [{low},{hi}] | {Q:6d} | {eta:>21s} | 2^{n//2}={2**(n//2):,} | {S:,} | -')
    else:
      S=l1_D(n)
      eta_inf=2*math.sqrt(2)/3
      eta_ub=eta_inf*(1+1/(2*(n-1)))
      eta_lb=eta_inf+(1-eta_inf)/(n-1)
      print(f'{n:3d} | {m:6d} | [analytical] | {Q:6d} | [{eta_lb:.6%},{eta_ub:.6%}] | 2^{n//2}={2**(n//2):,} | {S:,} | -')
  print('D visibility universal sandwich: eta_inf+(1-eta_inf)/(n-1) <= L/Q <= eta_inf + eta_inf/(2(n-1))')
  print('coefficient L1 formula = n(n-1)(2n-3)')
if __name__=='__main__':main()
