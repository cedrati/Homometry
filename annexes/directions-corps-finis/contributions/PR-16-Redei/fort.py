# Forme forte suggérée par l'argument de Rédei : S ⊂ AG(2,p), 3 ≤ |S| = n ≤ p, possédant AU MOINS UNE direction
# ordinaire (déterminée par exactement une paire) ⇒ |D(S)| ≥ n ?   (directions projectives, verticale comprise)
# Énumération exhaustive à translation près (un point fixé en (0,0)).
import itertools, sys
from collections import Counter
for p in (3,5,7):
    inv=[0]+[pow(x,p-2,p) for x in range(1,p)]
    pts=[(a,b) for a in range(p) for b in range(p) if (a,b)!=(0,0)]
    def d(P,Q): return 'inf' if P[0]==Q[0] else ((Q[1]-P[1])*inv[(Q[0]-P[0])%p])%p
    for n in range(3,p+1):
        worst=None; cnt=0; viol=0
        for R in itertools.combinations(pts,n-1):
            S=[(0,0)]+list(R)
            c=Counter(d(S[i],S[j]) for i in range(n) for j in range(i+1,n))
            if 1 not in c.values(): continue
            cnt+=1
            if len(c)<n:
                viol+=1
                if worst is None or len(c)<worst[0]: worst=(len(c),S)
        print(f"p={p} n={n}: ensembles avec direction ordinaire={cnt}, violations |D|<n : {viol}", f"pire : {worst}" if worst else "")
        sys.stdout.flush()
