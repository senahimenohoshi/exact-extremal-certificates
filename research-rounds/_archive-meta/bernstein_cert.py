import sympy as s
z,x=s.symbols('z x');T=s.Rational(19,40);H=s.Rational(8,5);D=(z*z+2*T)*(z*z+2*T+H*H)/(2*H)
g0=(12*z*z-35*z+24)/35+s.Rational(4,17)*(z*z-1)/D
gT=(12*z*z-35*z+24)/35+T*T/(10*z**3)+s.Rational(4,17)*(z*z-1-T*T)/D

def bern(p,a,b):
 pol=s.Poly(s.expand(p.subs(z,a+(b-a)*x)),x);n=pol.degree();c=[pol.nth(j) for j in range(n+1)]
 return [s.factor(sum(c[j]*s.binomial(k,j)/s.binomial(n,j) for j in range(k+1))) for k in range(n+1)]
for name,g in [('0',g0),('T',gT)]:
 N,den=s.fraction(s.factor(g-s.Rational(1,10000)))
 print('NAME',name,'den',s.factor(den),'degree',s.degree(N,z))
 for a,b in [(1,s.Rational(5,4)),(s.Rational(5,4),s.Rational(4,3)),(s.Rational(4,3),s.Rational(11,8)),(s.Rational(11,8),s.Rational(3,2)),(s.Rational(3,2),2)]:
  B=bern(N,s.Rational(a),s.Rational(b))
  print(a,b,'minBern',float(min(B)),'all pos',all(x>0 for x in B))
 for lower in [s.Rational(3,2),2,s.Rational(5,2),3]:
  p=s.Poly(s.expand(N.subs(z,lower+x)),x)
  print('tail',lower,'coeff nonnegative',all(v>=0 for v in p.all_coeffs()),'last5', [float(v) for v in p.all_coeffs()[-5:]])
