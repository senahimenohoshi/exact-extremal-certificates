import json
import sympy as sp
from fractions import Fraction
j=json.load(open('/mnt/data/bell_v20_reweight/model.json'))
counts=j['counts']; nums=[s['nums'] for s in j['strategies']]
A=sp.Matrix([[sp.Rational(row[k],counts[k]) for row in nums] for k in range(8)]+[[sp.Integer(1)]*len(nums)])
y=sp.Matrix([1,sp.Rational(1,2),sp.Rational(1,2),0,sp.Rational(-1,2),sp.Rational(-1,2),1,sp.Rational(1,2),1]);
print('shape',A.shape,'rank',A.rank(),'aug rank',A.row_join(y).rank())
sol=sp.linsolve((A,y));print(sol)
if sol!=sp.EmptySet:
 s=list(sol)[0]
 if all(v.is_Rational and v>=0 for v in s):
  print('ALL NONNEGATIVE rational',s,'sum',sum(s),'denoms',[v.q for v in s]);
  j['weights_exact']=[str(v) for v in s]
  with open('/mnt/data/bell_v20_reweight/model_exact.json','w') as h:json.dump(j,h,indent=2)
