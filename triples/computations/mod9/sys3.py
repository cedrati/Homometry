# Pour une configuration de triplets T (signee) et un nombre de points n : existe-t-il des differences de quadruplets Q
# avec (i) sous-triplets de Q = (n-3) T  et (ii) relation modulo 9 ? On teste modulo 3 (condition necessaire), et sur Q exact.
import sys,numpy as np
from collections import Counter
from itertools import combinations,product
def can3(t):return min(t,t[::-1])
def sub3(g):p,q,r=g;return [can3(x) for x in((p,q),(q,r),(p+q,r),(p,q+r))]
def pts(g):
    o=[0]
    for x in g:o.append(o[-1]+x)
    return o
def h(P,kind):
    """contribution symetrisee (v>0 -> coefficient), pour un type de points P"""
    c=Counter()
    def add(v):
        if v:c[abs(v)]+=1
    if kind=='q':
        s=sum(P)
        for d in P:add(s-4*d)
    elif kind=='t1':
        for a in P:
            for c_ in P:
                if c_==a:continue
                b=[x for x in P if x not in(a,c_)][0];add(2*a+b-3*c_)
    else:
        for a in P:
            b,c_=[x for x in P if x!=a];add(b+c_-2*a)
    return c
def G(S):
    c=Counter()
    for a,b,cc,d in product(S,repeat=4):
        v=a+b+cc-3*d
        if v:c[abs(v)]+=1
    return c
def check_formula():
    # la formule G_A-G_B = 6 hQ + 3 hT1 + 6 hT2 sur une vraie paire
    A=[0,1,2,3,4,6,7,8,11];B=[0,1,4,5,6,7,8,9,11]
    def ty(S,k):
        c=Counter()
        for t in combinations(S,k):g=tuple(t[i+1]-t[i] for i in range(k-1));c[min(g,g[::-1])]+=1
        return c
    T=Counter(ty(A,3));T.subtract(ty(B,3));Q=Counter(ty(A,4));Q.subtract(ty(B,4))
    F=Counter()
    for q,v in Q.items():
        for e,c in h(pts(q),'q').items():F[e]+=6*v*c
    for t,v in T.items():
        for e,c in h(pts(t),'t1').items():F[e]+=3*v*c
        for e,c in h(pts(t),'t2').items():F[e]+=6*v*c
    D=Counter(G(A));D.subtract(G(B));D={k:v for k,v in D.items() if v};F={k:v for k,v in F.items() if v}
    return D==F
print("formule exacte verifiee sur la paire a 9 points :",check_formula())
def rank3(M):
    M=M.copy()%3;r=0;R,C=M.shape
    for c in range(C):
        p=next((i for i in range(r,R) if M[i,c]),None)
        if p is None:continue
        M[[r,p]]=M[[p,r]];M[r]=(M[r]*M[r,c])%3  # inverse mod 3 = lui-meme
        for i in range(R):
            if i!=r and M[i,c]:M[i]=(M[i]-M[i,c]*M[r])%3
        r+=1
        if r==R:break
    return r
def test(TA,TB,n,N):
    T=Counter(map(can3,TA));T.subtract(map(can3,TB))
    qs=[can3(g) for g in product(range(1,N),repeat=3) if sum(g)<=N];qs=sorted(set(qs))
    ts=sorted({can3((p,s-p)) for s in range(2,N+1) for p in range(1,s)})
    ti={t:i for i,t in enumerate(ts)};E=3*N+1
    M=np.zeros((len(ts)+E,len(qs)+1),dtype=np.int64)
    for j,q in enumerate(qs):
        for t in sub3(q):M[ti[t],j]+=1
        for e,c in h(pts(q),'q').items():M[len(ts)+e,j]+=2*c
    for t,v in T.items():
        M[ti[t],-1]+=(n-3)*v
        for e,c in h(pts(t),'t1').items():M[len(ts)+e,-1]-=v*c
        for e,c in h(pts(t),'t2').items():M[len(ts)+e,-1]-=2*v*c
    M%=3;M=M[np.any(M,axis=1)]
    return rank3(M[:,:-1])==rank3(M)
cfg={'m4 (9 points)':([(1,5),(1,9),(2,4),(3,8)],[(1,2),(1,8),(4,6),(5,6)]),
     'm4 b':([(1,3),(2,10),(4,9),(5,6)],[(1,11),(2,4),(3,10),(4,5)]),
     'm4 c':([(1,7),(2,5),(2,11),(4,10)],[(1,10),(2,2),(5,8),(7,7)]),
     'm7 famille n=10':([(1,7),(1,7),(2,6),(2,12),(4,5),(4,8),(4,11)],[(2,2),(4,4),(1,8),(1,11),(7,5),(7,8),(8,6)])}
for k,(A,B) in cfg.items():
    for g in(1,2):
        A2=[(g*p,g*q) for p,q in A];B2=[(g*p,g*q) for p,q in B];N=max(p+q for p,q in A2+B2)
        r=[n for n in range(5,31) if test(A2,B2,n,N)]
        print(k,"echelle",g,"diametre",N,": n compatibles (5..30) :",r,flush=True)
