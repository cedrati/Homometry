# Are the vectors w of all pairs of given n and D linearly independent (Lemma 2)?
# Usage: python3 independent.py n,D n,D ...
import sys,numpy as np
from itertools import combinations
from collections import Counter,defaultdict
can=lambda a,b,c:tuple(sorted((b-a,c-b)))
tr=lambda S:Counter(can(*x) for x in combinations(S,3))
def pairs(n,D):
    H=defaultdict(list)
    for mid in combinations(range(1,D),n-2):
        S=(0,)+mid+(D,)
        if S>tuple(D-x for x in reversed(S)):continue
        k=0
        for x,y in combinations(S,2):k+=1<<(6*(y-x))
        H[k].append(S)
    P=[]
    for g in H.values():
        for A,B in combinations(g,2):
            w=tr(A);w.subtract(tr(B));P.append({k:v for k,v in w.items() if v})
    return P
if __name__=='__main__':
  for a in sys.argv[1:]:
    n,D=map(int,a.split(','));P=pairs(n,D)
    if not P:print(n,D,'no pair');continue
    K={k:i for i,k in enumerate(sorted({k for w in P for k in w}))}
    M=np.zeros((len(P),len(K)))
    for i,w in enumerate(P):
        for k,v in w.items():M[i,K[k]]=v
    E=(M**2).sum(1);r=np.linalg.matrix_rank(M)
    rat=np.where(M!=0,E[:,None]/np.maximum(M**2,1),np.inf).min(0)
    cov=min(max(rat[j] for j in np.nonzero(M[i])[0]) for i in range(len(P)))
    print('n',n,'D',D,'pairs',len(P),'types',len(K),'rank',r,'independent',r==len(P),'smallest E',int(E.min()),'worst pair with its best type',cov,flush=True)
