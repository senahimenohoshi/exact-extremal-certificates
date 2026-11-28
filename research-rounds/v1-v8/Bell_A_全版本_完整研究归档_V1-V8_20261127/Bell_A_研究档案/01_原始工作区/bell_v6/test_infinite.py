import json,math
import sympy as sp
X=json.load(open('/mnt/data/bell_v6/witness_D20_d8.json'))['integer_columns']
N=20;T=10**10
sqnorm=[sum(v*v for v in row) for row in X]
rt=[math.isqrt(L*T*T) for L in sqnorm]
f={}
for i in range(N):
 for j in range(i+1,N):
  vp=sum((X[i][a]+X[j][a])**2 for a in range(7))
  vm=sum((X[i][a]-X[j][a])**2 for a in range(7))
  f[i,j]=math.isqrt(vp*T*T)+math.isqrt(vm*T*T)

H0=sum(sqnorm)
t,u=sp.symbols('t u',integer=True)
Aroot=1414213563;Broot=10**9
for s in range(20):
 h=[1 if i<s else 0 for i in range(20)]
 Hs=sum(h[i]*sqnorm[i] for i in range(20))
 a=sum(f.values())+sum(rt)
 b=sum((h[i]+h[j])*F for (i,j),F in f.items())+sum((2*h[i]-1)*rt[i] for i in range(20))
 c=sum(h[i]*h[j]*F for (i,j),F in f.items())
 S=a*t*t+b*t+c
 n=20*t+s
 P=3*Broot*S*S-2*Aroot*T*T*(H0*t+Hs)*n*(n-1)*(2*n-1)
 poly=sp.Poly(sp.expand(P.subs(t,u+1)),u)
 coeff=list(reversed(poly.all_coeffs()))
 print('s',s,'min sign',min(1 if x>0 else -1 if x<0 else 0 for x in coeff),'signs',''.join('+' if x>0 else '-' if x<0 else '0' for x in coeff),'P1','positive' if P.subs(t,1)>0 else 'negative')
