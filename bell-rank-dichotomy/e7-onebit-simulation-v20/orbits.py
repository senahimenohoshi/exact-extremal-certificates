import importlib.util,numpy as np
p='/mnt/data/bell_v19_criticality/verify_v19.py'
s=importlib.util.spec_from_file_location('v19',p); m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
r=m.roots; r0=r[0]
sel=list(range(1,63)); ordered={(a,b):(i*62+j) for i,a in enumerate(sel) for j,b in enumerate(sel)}
lookup={m.line(x):idx for idx,x in enumerate(r)}
perms=[]
for normal in [x for x in r[1:] if m.dot(x,r0)==0]:
    perm=[];sg=[]
    for i in sel:
        x=m.reflect(r[i],normal)
        j=lookup[m.line(x)]
        perm.append(j-1)
        sg.append(1 if r[j]==x else -1)
    perms.append((np.asarray(perm,dtype=int),np.asarray(sg,dtype=int)))
V=62*62; orbit_idx=np.full(V,-1,dtype=int); factor=np.zeros(V,dtype=int)
classes=[];frustrated=[]
for i in range(V):
 if orbit_idx[i]!=-1:continue
 from collections import deque
 q=deque([i]); val={i:1}; orb=[]; broken=False
 while q:
  t=q.popleft();orb.append(t); x,y=divmod(t,62)
  for perm,sg in perms:
    u=perm[x]*62+perm[y];v=val[t]*sg[x]*sg[y]
    if u in val:
      if val[u]!=v:broken=True
    else:val[u]=v;q.append(u)
 if broken:
    ix=-2-len(frustrated);frustrated.append((len(orb),i))
 else:
    ix=len(classes);classes.append((len(orb),i))
 for t in orb:orbit_idx[t]=ix;factor[t]=val[t]

G=np.array([[m.dot(r[a],r[b])/8 for b in sel] for a in sel])
print('positive classes',len(classes),classes,'frustrated',len(frustrated),frustrated,'sum',sum(x[0] for x in classes+frustrated))
for k,(n,i) in enumerate(classes):
 mask=(orbit_idx==k);g=np.mean(G.ravel()[mask]*factor[mask]);print(k,'size',n,'target',g,'cross-check',np.max(np.abs(G.ravel()[mask]-g*factor[mask])))
np.savez('/mnt/data/bell_v20_reweight/orbits.npz',orbit_idx=orbit_idx.reshape((62,62)),factor=factor.reshape((62,62)),G=G,classes=np.array(classes),frustrated=np.array(frustrated),roots=np.array(r),sel=np.array(sel))
