# Familles polynomiales de degré k : point u = (u_0..u_k) ∈ F_p^{k+1}, valeur f_y(u) = Σ u_i y^i (évaluation, type Reed–Solomon).
# D = {y ∈ F_p : f_y non injective sur U}. Borne polynomiale (poids : X ↦ k, Y ↦ 1) si un y a exactement UNE collision :
#    |D| ≥ p − k (p − n + 1).   On teste la borne et on mesure l'écart à n (T exact seulement pour k = 1).
import random
from collections import Counter
random.seed(20261217)
def run(p,k,n,trials):
    viol=0;cnt=0;minD=None
    for _ in range(trials):
        U=set()
        while len(U)<n: U.add(tuple(random.randrange(p) for _ in range(k+1)))
        U=list(U); coll={}
        for y in range(p):
            v=Counter(sum(u[i]*pow(y,i,p) for i in range(k+1))%p for u in U); s=sum(x*(x-1)//2 for x in v.values())
            if s: coll[y]=s
        if 1 in coll.values():
            cnt+=1; d=len(coll); minD=d if minD is None else min(minD,d)
            if d < p-k*(p-n+1): viol+=1
    print(f"k={k} p={p} n={n}: ensembles avec un y ordinaire={cnt} ; min |D|={minD} ; borne p−k(p−n+1)={p-k*(p-n+1)} ; violations={viol}")
for (p,k,n) in [(7,1,5),(7,2,6),(11,2,9),(11,3,10),(13,3,12),(13,3,11),(17,3,15),(17,2,12)]: run(p,k,n,20000)
