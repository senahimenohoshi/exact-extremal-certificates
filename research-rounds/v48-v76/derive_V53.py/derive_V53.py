import sympy as s
b,p,h,r,a,c=s.symbols('b p h r a c',real=True)
I=s.eye(2);sx=s.Matrix([[0,1],[1,0]]);sy=s.Matrix([[0,-s.I],[s.I,0]]);sz=s.diag(1,-1)
G=[s.kronecker_product(sx,I),s.kronecker_product(sy,I),s.kronecker_product(sz,sx),s.kronecker_product(sz,sy),s.kronecker_product(sz,sz)]
B=a*s.I*G[0]*G[1]+c*s.I*G[2]*G[3]
X=b*s.eye(4)+p*G[0]+h*G[2]+r*G[4]+B
q=b*b+p*p+h*h+r*r+a*a+c*c
M=s.expand(X*X-q*s.eye(4))
N=[s.expand(G[i]*X+X*G[i]-2*([p,0,h,0,r][i])*s.eye(4)) for i in range(5)]
AA=[s.factor(s.trace(M*N[i])/4) for i in range(5)]
BB=s.Matrix(5,5,lambda i,j:s.factor(s.trace(N[i]*N[j])/4))
print('Ai=',AA)
print('BB=',BB)
print('vAi=',s.factor(p*AA[0]+h*AA[2]+r*AA[4]))
print('M2=',s.factor(s.trace(M*M)/4))
