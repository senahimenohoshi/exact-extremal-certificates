"""Convert optimized k=7 Euclidean strategies into compact integer witness files."""
import numpy as np, json, os
root='/mnt/data/bell_v6'
for n in range(13,21):
    arr=np.load(f'{root}/rank7_n{n}.npz')
    K=arr['K']
    scale=10**7
    integer=np.rint(K*scale).astype('int64').tolist()
    witness={'n':n,'rank':7,'integer_scale':scale,'integer_columns':integer,
             'notes':'Row i is a 7-dimensional integer vector. The two root observables for pair i<j use normalized k_i+k_j and k_i-k_j. See verify_fixed_dim.py.'}
    with open(f'{root}/witness_D{n}_d8.json','w') as f:json.dump(witness,f,indent=1)
    print('wrote',n, 'original float score',float(arr['score']))
