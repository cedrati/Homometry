# Premiers tests discriminants des généralisations (graine 20261217).
import itertools, random
from collections import Counter
from fractions import Fraction
random.seed(20261217)
def inv(x,p): return pow(x%p,p-2,p)
# (G-dim) AG(3,p) : directions = points projectifs du plan à l'infini. T en dimension 3 : direction ordinaire ⇒ |D| ≥ n ?
def dir3(P,Q,p):
    v=[(Q[i]-P[i])%p for i in range(3)]
    for i in range(3):
        if v[i]: c=inv(v[i],p); return tuple((x*c)%p for x in v)
def test_dim3(p,n,trials):
    viol=0;cnt=0;slack=Counter()
    pts=[(a,b,c) for a in range(p) for b in range(p) for c in range(p)]
    for _ in range(trials):
        U=random.sample(pts,n); C=Counter(dir3(U[i],U[j],p) for i in range(n) for j in range(i+1,n))
        if 1 in C.values() and len(C)>1:
            cnt+=1; slack[len(C)-n]+=1
            if len(C)<n: viol+=1
    print(f"AG(3,{p}) n={n}: ensembles à direction ordinaire={cnt}, violations |D|<n : {viol}, min |D|-n = {min(slack) if slack else None}")
# (G-nl) famille quadratique f_y(a,b,c) = b − y a − y² c sur F_p : paramètres de collision D = {y : f_y non injective sur U}.
def test_quad(p,n,trials):
    pts=[(a,b,c) for a in range(p) for b in range(p) for c in range(p)]
    worst=None;cnt=0
    for _ in range(trials):
        U=random.sample(pts,n)
        coll=Counter()
        for y in range(p):
            vals=Counter((b-y*a-y*y*c)%p for a,b,c in U)
            pairs=sum(v*(v-1)//2 for v in vals.values())
            if pairs: coll[y]=pairs
        if 1 in coll.values():
            cnt+=1; d=len(coll)
            if worst is None or d-n<worst[0]: worst=(d-n,d,U)
    print(f"famille quadratique p={p} n={n}: ensembles avec un paramètre « ordinaire »={cnt}, min (|D|-n) = {worst[0] if worst else None} ; borne polynomiale prédite |D| ≥ 2n−2−p = {2*n-2-p}")
# (G-R) cas rationnel : points entiers d'une grille, directions par pente exacte. T vaut-il sur Q ?
def test_Q(n,G,trials):
    pts=[(a,b) for a in range(G) for b in range(G)]
    def d(P,Q): return 'inf' if P[0]==Q[0] else Fraction(Q[1]-P[1],Q[0]-P[0])
    viol=0;cnt=0;ex=None
    for _ in range(trials):
        U=random.sample(pts,n); C=Counter(d(U[i],U[j]) for i in range(n) for j in range(i+1,n))
        if 1 in C.values() and len(C)>1:
            cnt+=1
            if len(C)<n: viol+=1; ex=ex or (U,len(C))
    print(f"Q (grille {G}x{G}) n={n}: ensembles à direction ordinaire={cnt}, violations |D|<n : {viol}", f"exemple : {ex}" if ex else "")
for p,n in [(5,4),(5,6),(7,5),(7,8)]: test_dim3(p,n,20000)
for p,n in [(7,4),(7,6),(11,6),(11,9),(13,8)]: test_quad(p,n,20000)
for n,G in [(4,4),(5,4),(6,5),(7,5),(8,6)]: test_Q(n,G,30000)
