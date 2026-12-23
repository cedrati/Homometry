# Structure du cas résiduel : lignes L_W = {Y : D_Y ⊆ W}, |W| = n+1. Taille max d'un couplage induit
# (paires inter-composantes : parallèles ou croisées dans W) dans le graphe "croisement hors de W", temps distincts.
import itertools
from collections import Counter
def run(p,n):
    inv=lambda x:pow(x%p,p-2,p); stat=Counter(); ex=None
    for V in itertools.combinations(range(p),n):
        if V[0]!=0 or V[1]!=1: continue
        for Wr in itertools.combinations(range(2,p),n-1):
            W=set((0,1)+Wr)
            L=[(s,a) for s in range(1,p) for a in range(p) if {((v-a)*inv(s))%p for v in V}<=W]
            bad={}
            for i,j in itertools.combinations(range(len(L)),2):
                if L[i][0]!=L[j][0]:
                    t=((L[j][1]-L[i][1])*inv(L[i][0]-L[j][0]))%p
                    if t not in W: bad[(i,j)]=t
            adj=lambda i,j:(min(i,j),max(i,j)) in bad
            best=0
            for k in (1,2):
                for es in itertools.combinations(bad,k):
                    vs=[v for e in es for v in e]
                    if len(set(vs))<2*k or len({bad[e] for e in es})<k: continue
                    if all(not adj(x,y) for a,b in itertools.combinations(es,2) for x in a for y in b):
                        best=k
                        if k==2 and ex is None: ex=(V,sorted(W),[(L[a],L[b]) for a,b in es],[bad[e] for e in es])
                        break
            stat[(len(L),len(bad),best)]+=1
    print(f"p={p} n={n} (|L_W|, |arêtes hors W|, couplage induit max) -> nb (V,W):",dict(stat))
    if ex: print("   exemple couplage induit 2 :",ex)
for p,n in [(7,2),(11,2),(13,2),(7,3),(11,3),(13,3)]: run(p,n)
