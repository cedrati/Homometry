# Cas extrémaux du problème D (nombre de directions hors {q_i} = τ − 1) : structure des pentes w (droites verticales duales).
import itertools
from collections import Counter
def run(p,tau):
    inv=[0]+[pow(x,p-2,p) for x in range(1,p)]
    pts=[(w,a) for w in range(1,p) for a in range(p) if (w,a)!=(1,0)]
    d=lambda A,B: None if A[0]==B[0] else ((B[1]-A[1])*inv[(A[0]-B[0])%p])%p
    st=Counter(); ex=None
    for rest in itertools.combinations(pts,2*tau-1):
        S=[(1,0)]+list(rest); k=len(S)
        cnt=Counter(d(S[i],S[j]) for i in range(k) for j in range(i+1,k)); cnt.pop(None,None)
        def matchings(L):
            if not L: yield []; return
            a=L[0]
            for b in L[1:]:
                for m in matchings([x for x in L if x not in (a,b)]): yield [(a,b)]+m
        for M in matchings(list(range(k))):
            qs=[d(S[a],S[b]) for a,b in M]
            if None in qs or any(cnt[q]!=1 for q in qs) or len(set(qs))<tau: continue
            if len(cnt)-tau==tau-1:
                ws=Counter(w for w,_ in S); key=tuple(sorted(ws.values(),reverse=True))
                st[key]+=1
                if ex is None: ex=(S,[(S[a],S[b]) for a,b in M])
    print(f"p={p} tau={tau} : cas extrémaux par profil des multiplicités de pente w : {dict(st)} ; exemple : {ex}")
run(5,2); run(7,2); run(5,3); run(7,3)
