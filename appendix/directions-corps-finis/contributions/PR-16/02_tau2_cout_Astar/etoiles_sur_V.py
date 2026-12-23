# Directions de A* concourantes en un point passif (t0, v0), v0 ∈ V : T = t0·(1 + X), X = {0} ∪ (V − v0)·S, S = {(v0 − a_i)^-1}.
# Contrôle : T recalculé directement ; meilleur coût de classe (max sur dilatations, formule fermée démontrée).
import itertools
from math import comb
AS=[0,1,15,36,66,70,91]
def cost(T,p):
    T=sorted(T)
    g=[p-1] if len(T)==1 else [(T[(i+1)%len(T)]-T[i]-1)%p for i in range(len(T))]
    c=k=0
    while True:
        N=sum(max(x-k,0) for x in g)
        if N<=1: return c
        c+=N*(N-1)//2; k+=1
def isAP(X,p):
    X=set(X)
    if len(X)<=2: return True
    return any({(a+i*d)%p for i in range(len(X))}==X for a in X for d in range(1,p))
def Tdirect(V,lines,p):
    allL=[(0,v) for v in V]+lines; T=set()
    for (w1,a1),(w2,a2) in itertools.combinations(allL,2):
        if w1!=w2: T.add((a2-a1)*pow(w1-w2,p-2,p)%p)
    return T
for p in (17,19,23,29):
    for s in (2,3,4,5):
        res=[]; bad=0
        for I in itertools.combinations(range(7),s):
            V=sorted({AS[i]%p for i in range(7) if i not in I})
            for v0 in V:
                if any(AS[i]%p==v0 for i in I): continue  # vitesse nulle : pas un actif
                lines=sorted({((v0-AS[i])%p, AS[i]%p) for i in I})   # t0 = 1
                S={pow(v0-AS[i],p-2,p) for i in I}
                X={0}|{((v-v0)*x)%p for v in V for x in S}
                T=Tdirect(V,lines,p)
                if T!={(1+x)%p for x in X}: bad+=1
                best=max(cost({(m*t)%p for t in T},p) for m in range(1,p))
                ap=isAP(X,p)
                if ap!=(best==comb(p-len(T)+1,3)): bad+=1
                res.append((best,len(T),ap,len(V),tuple(I),v0))
        res.sort(reverse=True)
        nap=sum(r[2] for r in res)
        print(f"p={p} s={s}: {len(res)} etoiles sur V, {nap} avec X progression, ecarts={bad}; meilleure: cout={res[0][0]} |T|={res[0][1]} AP={res[0][2]} n={res[0][3]} I={res[0][4]} v0={res[0][5]}" if res else f"p={p} s={s}: aucune")
