#!/usr/bin/env python3
"""V89: independently check the orthogonal-block upper bound and constants.
High precision is used only for finite-d illustrations; analytic identities use SymPy.
"""
import sympy as s
import mpmath as mp
mp.mp.dps=90
A=s.sqrt(2)/8; B=5*s.sqrt(2)/128; H=107*s.sqrt(2)/128-1
z=s.symbols('z',positive=True)
D=s.symbols('D',positive=True)
# a_j = A /j + 3B/(j(j+2)); its inverse asymptotics
aj=A/z+3*B/(z*(z+2))
print('a_j exact:',s.factor(aj))
print('1/a_j series:',s.series(1/aj,z,s.oo,2))
assert s.simplify(aj - s.sqrt(2)*(16*z+47)/(128*z*(z+2)))==0
c0=s.simplify(H/A)
c2=s.simplify(H/(A-3*B))
print('single-block critical constant:',c0, float(c0))
print('two-block critical constant:',c2,float(c2))
assert s.simplify(c0-(s.Rational(107,16)-4*s.sqrt(2)))==0
assert s.simplify(c2-(107-64*s.sqrt(2)))==0

# Exact asymptotic expression for J_D = sum 1/a_{d_j} with proportions p_j
p,q=s.symbols('p q', positive=True)
for pp in [(s.Rational(1,2),s.Rational(1,2)),(s.Rational(1,3),s.Rational(2,3))]:
    J=s.simplify(1/aj.subs(z,pp[0]*D)+1/aj.subs(z,pp[1]*D))
    print('two blocks fractions',pp,'harmonic cost asymptotics:',s.series(1/J,D,s.oo,4))

# e_(d-1) use mpmath gamma expression, bounded energy independent of configuration
sqrt2=mp.sqrt(2); An=sqrt2/8; Bn=5*sqrt2/128; Hn=107*sqrt2/128-1
def eval_e(k):
    return mp.e**((k-1)*mp.log(2)+2*mp.loggamma(mp.mpf(k)/2)-mp.log(mp.pi)/2-mp.loggamma(mp.mpf(k)-mp.mpf('0.5')))
def cost(dj):
    dj=mp.mpf(dj)
    return An/dj+3*Bn/(dj*(dj+2))
for n in [100,300,1000,3000]:
  for blocks in [2,3]:
    sizes=[n//blocks]*blocks
    sizes[-1]=n-sum(sizes[:-1])
    harmonic=1/sum(1/cost(t) for t in sizes)
    no_diag=sqrt2-harmonic
    gap=(no_diag-eval_e(n-1))*n*n
    print('d',n,'blocks',blocks,'sizes',sizes,'scaled upper-vs-reference',mp.nstr(gap,19), 'limit',mp.nstr((31-15*blocks)*sqrt2/128,19))
    if n>=300 and blocks>=3:
      assert no_diag<eval_e(n-1)
  # two blocks with N=floor(16*d²) or ceil(17*d²)
  sizes=[n//2,n-n//2]
  harmonic=1/sum(1/cost(t) for t in sizes)
  denom=sqrt2-harmonic-eval_e(n-1)
  print('d',n,'two-block exact necessary N/d²:',mp.nstr(Hn/denom/n**2,19) if denom>0 else 'impossible')
print('V89 exact identities and independent numeric asymptotics PASS')
