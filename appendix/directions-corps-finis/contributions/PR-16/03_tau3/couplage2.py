# Couplages induits de taille 2 du cas résiduel : rapports λ = s_Z/s_Y des quasi-symétries σ = Y⁻¹Z, et forme de W.
import itertools
from collections import Counter
def run(p,n,show=2):
    inv=lambda x:pow(x%p,p-2,p); C=Counter(); k=0
    for Vr in itertools.combinations(range(2,p),n-2):
        V=(0,1)+Vr
        for w in range(p):
            if w in V: continue
            W=set(V)|{w}
            L=[(s,a) for s in range(1,p) for a in range(p) if {((v-a)*inv(s))%p for v in V}<=W]
            bad={}
            for i,j in itertools.combinations(range(len(L)),2):
                if L[i][0]!=L[j][0]:
                    t=((L[j][1]-L[i][1])*inv(L[i][0]-L[j][0]))%p
                    if t not in W: bad[(i,j)]=t
            adj=lambda i,j:(min(i,j),max(i,j)) in bad
            for e,f in itertools.combinations(bad,2):
                if len(set(e)|set(f))<4 or bad[e]==bad[f]: continue
                if any(adj(x,y) for x in e for y in f): continue
                lam=lambda e:(L[e[1]][0]*inv(L[e[0]][0]))%p
                l1,l2=sorted([lam(e),lam(f)]); key=(l1 if l1*l1%p!=1 else -1, l2 if l2*l2%p!=1 else -1)
                C[key]+=1; k+=1
                if k<=show: print(f"   p={p} n={n} V={V} W={sorted(W)} temps={bad[e]},{bad[f]} λ={lam(e)},{lam(f)}")
    print(f"p={p} n={n}: couplages induits 2 = {k}; rapports (−1 = réflexion) : {dict(C)}")
for p,n in [(13,2),(17,2),(13,4),(17,4),(19,4),(13,6)]: run(p,n)
