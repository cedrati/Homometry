# Checks, for every P with diameter 2h <= 18, the steps of the proof of Theorem 4 (coordinates doubled so that the centre is 0).
from collections import Counter
from itertools import combinations
def T(P):
    c=Counter()
    for x,y,z in combinations(sorted(P),3): c[(y-x,z-y)]+=1
    return c
def t(P):
    c=T(P); return sum(abs(c[(p,q)]-c[(q,p)]) for p,q in {(min(k),max(k)) for k in c} if p<q)
def asym(P,L):
    c=T(P); return sum(abs(c[(p,L-p)]-c[(L-p,p)]) for p in range(1,L) if 2*p<L)
n=one=c1=c2=0
for D in range(2,19):
    for m in range(1<<(D-1)):
        P=[0]+[i+1 for i in range(D-1) if m>>i&1]+[D]
        S=set(P); n+=1
        odd=[x for x in P if D-x not in S]
        assert (t(P)==1)==(len(P)==3 and len(odd)==1)
        assert asym(P,D)==len(odd)
        if len(odd)!=1: continue
        one+=1
        Q=[2*x-D for x in P]; a=2*odd[0]-D
        if a<0: Q=sorted(-x for x in Q); a=-a
        h=D; I=[x for x in Q if x not in(-h,h,a)]
        if not I: continue
        b=max(I)
        pairs=lambda s:[(u,v) for u in Q for v in Q if v-u==s]
        if b<a: c1+=1; assert pairs(a+h)==[(-h,a)] and asym(Q,a+h)>0
        else: c2+=1; assert sorted(pairs(b+h))==[(-h,b),(-b,h)] and asym(Q,b+h)>0
print("sets",n,"one unpaired point",one,"case b<a",c1,"case b>a",c2,"no failure")
