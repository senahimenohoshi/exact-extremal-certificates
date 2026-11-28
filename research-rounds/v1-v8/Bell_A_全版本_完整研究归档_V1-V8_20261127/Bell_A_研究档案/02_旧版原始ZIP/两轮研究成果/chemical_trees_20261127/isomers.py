"""Enumerate unlabelled carbon trees by leaf addition, with exact score intervals."""
from collections import Counter
from itertools import combinations

def canonical(tree):
    def rooted(v,parent):
        children=sorted(rooted(w,v) for w in tree[v] if w!=parent)
        return '('+''.join(children)+')'
    return min(rooted(v,-1) for v in range(len(tree)))

def extend(trees):
    next_size={}
    for tree in trees:
        for v,adj in enumerate(tree):
            if len(adj)==4:
                continue
            child=list(tree)
            child[v]=adj+(len(tree),)
            child.append((v,))
            next_size.setdefault(canonical(child),child)
    return next_size.values()

def root_floor(base,n,scale):
    lo,hi=scale,base*scale+1
    target=base*scale**n
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**n<=target:
            lo=mid
        else:
            hi=mid
    return lo

def check():
    trees=[[(1,),(0,)]]
    scale=10**12
    for n in range(2,14):
        low2,low3=[root_floor(base,n,scale) for base in (2,3)]
        q,r=divmod(n,10)
        k=(1,1,2,2,2,3,3,3,4,4)[r]
        expected=(4*q+k,3*q+r+2-2*k,2*q+k-2,q)
        winners=[]
        other_upper=[]
        for tree in trees:
            deg=[len(adj) for adj in tree]
            profile=tuple(deg.count(i) for i in range(1,5))
            gaps=Counter(abs(i-j) for i,j in combinations(deg,2))
            low=scale*gaps[1]+low2*gaps[2]+low3*gaps[3]
            if profile==expected:
                winners.append(low)
            else:
                other_upper.append(low+gaps[2]+gaps[3])
        assert len(set(winners))==1
        assert not other_upper or max(other_upper)<min(winners)
        if n==10:
            assert (len(winners),len(trees))==(17,75)
        print(n,len(winners),len(trees))
        if n<13:
            trees=extend(trees)
if __name__=='__main__':
    check()
