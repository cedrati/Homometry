# Forme forte : la borne |D(S)| ≥ n est-elle atteinte ? (minimum de |D(S)| − n parmi les ensembles à direction ordinaire)
import itertools
from collections import Counter
for p in (5,7):
    inv=[0]+[pow(x,p-2,p) for x in range(1,p)]
    pts=[(a,b) for a in range(p) for b in range(p) if (a,b)!=(0,0)]
    d=lambda P,Q:'inf' if P[0]==Q[0] else ((Q[1]-P[1])*inv[(Q[0]-P[0])%p])%p
    for n in range(3,min(p,6)+1):
        h=Counter()
        for R in itertools.combinations(pts,n-1):
            S=[(0,0)]+list(R); c=Counter(d(S[i],S[j]) for i in range(n) for j in range(i+1,n))
            if 1 in c.values(): h[len(c)-n]+=1
        print(f"p={p} n={n} : |D|-n -> effectif : {dict(sorted(h.items()))}")
