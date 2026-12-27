# raw leaves (p,q unordered) -> pieces in the chamber p>=q, exact; duplicates removed. usage: m out raw...
import sys
from math import gcd
m=int(sys.argv[1]); n=4*m; out=set(); nraw=0
def prim(v):
    g=0
    for x in v: g=gcd(g,x)
    return tuple(x//g for x in v)
def split(R,ineqs,t):
    while t<2*m:
        f=[r[2*t]-r[2*t+1] for r in R]
        if min(f)<0<max(f): break
        t+=1
    if t==2*m: yield R; return
    tight=[frozenset(i for i in range(n) if r[i]==0)|frozenset(n+k for k,g in enumerate(ineqs) if r[2*g]==r[2*g+1]) for r in R]
    new=[r for r,x in zip(R,f) if x==0]
    for i in range(len(R)):
        for j in range(len(R)):
            if f[i]>0>f[j]:
                Z=tight[i]&tight[j]
                if any(Z<=tight[k] for k in range(len(R)) if k not in(i,j)): continue
                new.append(prim([f[i]*b-f[j]*a for a,b in zip(R[i],R[j])]))
    for s in (1,-1): yield from split([r for r,x in zip(R,f) if s*x>0]+new,ineqs+[t],t+1)
for fn in sys.argv[3:]:
    for l in open(fn):
        nraw+=1; p=l.split('|'); R=[]
        for i,q in enumerate(p[:-1]):
            v=list(map(int,q.split())); R.append(prim(v[1:] if i==0 else v))
        for P in split(R,[],0):
            Q=[list(r) for r in P]
            for t in range(2*m):
                if any(r[2*t]<r[2*t+1] for r in P):
                    for r in Q: r[2*t],r[2*t+1]=r[2*t+1],r[2*t]
            # sort the types on each side by their value vectors, and choose the side order
            col=[tuple((r[2*t],r[2*t+1]) for r in sorted(Q)) for t in range(2*m)]
            def key(cols):
                rr=sorted(tuple(x for c in cols for x in c[k]) for k in range(len(Q))); return tuple(rr)
            A=sorted(col[:m]);B=sorted(col[m:]); out.add(min(key(A+B),key(B+A)))
with open(sys.argv[2],'w') as f:
    for K in sorted(out): f.write(str(len(K))+' '+' | '.join(' '.join(map(str,r)) for r in K)+' |\n')
print('raw leaves',nraw,'distinct chamber pieces',len(out))
