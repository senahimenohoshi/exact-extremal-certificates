#!/usr/bin/env python3
"""V92 exact integer inequality: 20D tripartite subspace energy impossibility."""
from fractions import Fraction as Q
# c(j) = sqrt(2)*r(j); directly reconstruct V89 bound
r=lambda j:Q(16*j+47,128*j*(j+2))
u=1-1/(1/r(6)+2/r(7))
assert u==Q(1086821,1094400)
e=Q(57933824,41250615)
diff=e*e-2*u*u
assert diff==Q(550745952670743839,12545654080228577280000)>0
print('U_infinite = (1086821/1094400)*sqrt(2)')
print('e_19 = 57933824/41250615')
print('e_19^2-U_infinite^2 =',diff,' >0')
print('V92 EXACT INTEGER CERTIFICATE PASS')
