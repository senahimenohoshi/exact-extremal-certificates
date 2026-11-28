import numpy as np
from opt_rank import roots
L={10:805,11:1088,12:1430,13:1837,14:2315,15:2870,16:3506,17:4230,18:5047,19:5964,20:6985}

def run(n,k=7,restarts=80,steps=260):
    R=roots(n);m=R.shape[0]
    rng=np.random.default_rng(110333+n+k)
    opt=(-1,None)
    for s in range(restarts):
        U=rng.standard_normal((m,k)); U/=np.linalg.norm(U,axis=1,keepdims=True)
        for t in range(steps):
            Z=R@(R.T@U)
            U=Z/np.linalg.norm(Z,axis=1,keepdims=True)
        K=R.T@U
        score=(K*K).sum()
        if score>opt[0]:opt=(score,K)
    return opt

for n in range(10,21):
    row=[]
    for k in [5,6,7]:
        score,K=run(n,k)
        row.append(f'{k}:{score:.5f} ({score-L[n]:+.4f})')
        if k==7 and score>L[n]:np.savez(f'/mnt/data/bell_v6/rank7_n{n}.npz', K=K, score=score)
    print(n,L[n],*row,flush=True)
