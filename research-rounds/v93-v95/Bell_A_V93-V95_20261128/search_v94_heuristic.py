# This is an optional floating-point heuristic used to DISCOVER a rational seed.
# The rigorous proof is in verify_v94_120.py; never use this numerical search as a certificate.
import numpy as np, json, math
H=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],float)
D=np.diag([-1,1,1,1]); U=np.vstack([np.eye(4),H/2,H@D/2]);
assert np.allclose(np.abs(U[4:8]@U[8:].T),.5)
ref=640/231-math.sqrt(2)
rng=np.random.default_rng(202611280093)
def Rv():
 vs=rng.integers(-5,6,size=(3,4));R=np.eye(4)
 for v in vs:
  norm=v@v
  if norm:R=(np.eye(4)-2*np.outer(v,v)/norm)@R
 return R,vs

def E(x):
 z=np.clip(x@x.T,-1,1)
 np.fill_diagonal(z,1)
 return np.sqrt(1+np.sqrt(np.maximum(0,1-z*z))).mean()
best=(-1,None,0)
for i in range(50000):
 out=[U];par=[]
 for j in range(4):
  R,v=Rv();out.append(U@R.T);par.append(v.tolist())
 val=E(np.vstack(out))
 if val>best[0]:
  best=(val,par,i)
  if val-ref>2e-4:print('found',i, val, val-ref,flush=True)
print('FINAL',best[0],best[2],best[0]-ref)
with open(str(__import__('pathlib').Path(__file__).resolve().parent/'V94_5copy_params_reproduced.json'),'w') as f:
 json.dump({'seed':202611280093,'iterations':50000,'best_trial':best[2], 'frames_reflections':best[1], 'float_energy':best[0], 'note':'One base MUB 12-vector frame plus four rational 3-Householder rotations per 4-dimensional block. Repeat in orthogonal blocks to obtain 120 8-dimensional directions.'},f,indent=2)
