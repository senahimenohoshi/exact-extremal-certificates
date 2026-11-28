import numpy as np,json
x=json.load(open(__import__('pathlib').Path(__file__).resolve().parent/'classical_D20_D189.json'))
for n in [20,28,33,52,100]:
 t=np.array(x[str(n)]['strategy'],dtype=np.int64)
 s=np.arange(n)
 idx=np.arange(n)
 def make_roots(n):
  z=[]
  for i in range(n):
   for j in range(i+1,n):
    for eps in [1,-1]:
     r=np.zeros(n,dtype=int);r[i]=1;r[j]=eps;z.append(r)
  return np.array(z)
 R=make_roots(n)
 def response(v):
  u=np.array([np.sign(z) * (2*abs(z)+1) if z!=0 else 1 for z in v],dtype=int)
  prod=R@u
  assert np.all(prod!=0)
  return np.sign(prod)
 b0=response(s);b1=response(t)
 # roots are /sqrt(2); Gram=R R^T/2
 B0=(R.T@b0);B1=(R.T@b1)
 assert np.array_equal(B0,2*s)
 assert np.array_equal(B1,2*t)
 T0=(R@B0)//2;T1=(R@B1)//2
 score=int(np.maximum(abs(T0),abs(T1)).sum())
 print(n,score,x[str(n)]['score'])
 assert score==x[str(n)]['score']
