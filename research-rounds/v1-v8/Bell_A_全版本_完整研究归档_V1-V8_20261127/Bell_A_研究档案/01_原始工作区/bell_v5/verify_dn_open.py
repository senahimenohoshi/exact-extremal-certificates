"""Non-closure check: valid lower bound and integer-lattice upper bound only.
Do not claim that either bound is exact for n=28,29,30.
"""
from verify_dn_v4 import witness_score,exact_upper
W={
 28:(4,8,18,-27,24,-5,25,-26,19,23,-21,3,-9,-20,-12,15,22,-7,16,2,17,-14,-6,0,11,-13,-1,-10),
 29:(-27,-22,18,-3,0,7,26,-24,11,-25,19,28,-21,-23,-12,-9,-2,-20,17,5,8,10,15,-16,14,-13,-4,-1,6),
 30:(0,27,29,23,13,-18,-26,28,3,-6,-8,25,22,-17,-20,12,-1,24,21,-5,19,9,-15,10,-14,-16,-2,-4,-7,-11),
}
for n,w in W.items():
 assert sorted(map(abs,w))==list(range(n))
 lower=witness_score(w);upper=exact_upper(n)
 assert lower==upper-1,(n,lower,upper)
 print(f'D_{n}: only VERIFIED INTERVAL [{lower}, {upper}] (NOT an exact value)')
