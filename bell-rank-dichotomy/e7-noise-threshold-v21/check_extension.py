import json,sys,itertools
from fractions import Fraction as F
from pathlib import Path
j=json.loads((Path(__file__).parent/'deps'/'model_exact.json').read_text())
R=[]
for i,k in itertools.combinations(range(8),2):R.append(tuple(2*((q==k)-(q==i)) for q in range(8)))
for tri in itertools.combinations(range(7),3):
 pos=set(tri)|{7};R.append(tuple(1 if k in pos else -1 for k in range(8)))
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
sgn=[0 if dot(R[0],r)==0 else (1 if dot(R[0],r)>0 else -1) for r in R[1:]]
weights=[F(s) for s in j['weights_exact']]
out=F(0)
print('nonorthog',sum(x!=0 for x in sgn))
for w,s in zip(weights,j['strategies']):
 a=s['alice'];msg=s['msg']
 T=[sum(x*a[i] for i,x in enumerate(sgn) if msg[i]==t) for t in (0,1)]
 c=F(sum(abs(x) for x in T),32)
 out+=w*c
 print('weight',w,'column maxima',T,'max coordinate',str(c),'weighted',str(c*w))
print('sum coord max',out,'target',F(1,2),'gap',F(1,2)-out)
