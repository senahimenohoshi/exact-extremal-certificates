from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from itertools import combinations
from numba import njit
R=[]
for i,j in combinations(range(8),2):R.append([2*((k==j)-(k==i)) for k in range(8)])
for tri in combinations(range(7),3):
 p=set(tri)|{7};R.append([1 if k in p else -1 for k in range(8)])
R=np.array(R,dtype=np.int64)
S=R@R.T//4;np.fill_diagonal(S,0)
@njit
def optimize(S,seeds,steps,seed=2):
 np.random.seed(seed)
 best=-1;bestB=np.zeros((2,63),dtype=np.int64)
 for restart in range(seeds):
  b=np.random.randint(0,2,(2,63))*2-1
  sums=np.zeros((2,63),dtype=np.int64)
  for k in range(2):
   for i in range(63):
    for j in range(63):sums[k,i]+=S[i,j]*b[k,j]
  val=0
  for i in range(63): val+=max(abs(sums[0,i]),abs(sums[1,i]))
  if val>best:
   best=val;bestB=b.copy()
  for step in range(steps):
   k=np.random.randint(0,2);j=np.random.randint(0,63)
   trial=0
   for i in range(63):
    x=sums[k,i]-2*b[k,j]*S[i,j]
    y=sums[1-k,i]
    trial+=max(abs(x),abs(y))
   # Cooling and reheating, accept occasional negative moves
   temp=1.5+15*(1-(step%5000)/5000.)**2
   if trial>=val or np.random.random()<np.exp((trial-val)/temp):
    for i in range(63):sums[k,i]-=2*b[k,j]*S[i,j]
    b[k,j]=-b[k,j];val=trial
   if val>best:
    best=val;bestB=b.copy()
  if restart%100==0:
   print('restart',restart,'best',best)
 return best,bestB
if __name__=='__main__':
 bval,B=optimize(S,120,14000)
 print('FINAL best',bval)
 np.save(Path(__file__).with_name('best_offdiag_B.npy'),B)
