from fractions import Fraction as F
L={10:805,11:1088,12:1430,13:1837,14:2315,15:2870,16:3506,17:4230,18:5047,19:5964,20:6985}
E=F(48,35)

def Fcdf(x):return F(1,2)+F(3,4)*x-F(1,4)*x**3

def Phi(y):
 k=(y+F(1,2)).numerator//(y+F(1,2)).denominator
 return F(k,12)+(y-k)**3/3

def quantileIntegral(a,b,N):return (Phi(N*b)-Phi(N*a))/N**3

def J_lower(n,K):
 # exploit left/right symmetry; integrate only 0..1 and double
 N=2*n
 J=F(0)
 for i in range(K):
  a,b=F(i,K),F(i+1,K)
  # f(t) decreasing t>=0 and positive
  fmax=F(3,4)*(1-a*a)
  J+=quantileIntegral(Fcdf(a),Fcdf(b),N)/fmax
 return 2*J

def bound(n,J):
 delta=F(16,3)*J
 return F(n,2)*(E*n-1-n*delta)**2

for n in range(10,21):
 print('N',n,end=' ')
 for K in (2,10,30,100):
  j=J_lower(n,K); u=bound(n,j)
  print('K',K,'Qmax-L',round(float(u-L[n]),5),end=' | ')
 print('')
