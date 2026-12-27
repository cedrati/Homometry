# Ceiling of the simple witnesses: smallest energy in the convex hull of the vectors w with w_t >= 1.
# Usage: python3 ceilings.py n Dmin Dmax
import sys,numpy as np
from itertools import combinations
from collections import Counter,defaultdict
from scipy.optimize import nnls
can=lambda a,b,c:tuple(sorted((b-a,c-b)))
def tr(S):return Counter(can(*x) for x in combinations(S,3))
n=int(sys.argv[1])
for D in range(int(sys.argv[2]),int(sys.argv[3])+1):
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
    if not P:continue
    res={}
    for t in {k for w in P for k in w}:
        Q=[{k:v*(1 if w[t]>0 else -1) for k,v in w.items()} for w in P if t in w]
        K={k:i for i,k in enumerate(sorted({k for w in Q for k in w}))}
        M=np.zeros((len(K),len(Q)))
        for j,w in enumerate(Q):
            for k,v in w.items():M[K[k],j]=v
        x,_=nnls(np.vstack([M,1e4*np.ones(len(Q))]),np.r_[np.zeros(len(K)),1e4]);x/=x.sum();res[t]=(((M@x)**2).sum(),len(Q),min((M**2).sum(0)))
    v=sorted(r[0] for r in res.values())
    cov=min(max(res[t][0] for t in w) for w in P)
    print('n',n,'D',D,'pairs',len(P),'smallest E',min(sum(x*x for x in w.values()) for w in P),'ceiling for the worst pair with its best type: %.2f'%cov,flush=True)
