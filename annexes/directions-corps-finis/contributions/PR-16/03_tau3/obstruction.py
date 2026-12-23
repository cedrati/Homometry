# Cas résiduel de τ = 3 : toutes les visites de B dans W, |W| = n+1.
# Existe-t-il 3 paires d'actifs (Y_j, Z_j), chacune croisée hors de W (arête), à instants distincts,
# telles que toute paire inter-composantes soit parallèle ou croisée DANS W (donc sur un passif) ?
# (= couplage induit de taille 3 dans le graphe "croisement hors de W").  Recherche exhaustive, petits p.
import itertools, sys
def run(p,n):
    inv=lambda x:pow(x%p,p-2,p); found=0; tested=0
    for V in itertools.combinations(range(p),n):
        if V[0]!=0 or (n>=2 and V[1]!=1): continue          # normalisation affine des valeurs
        for Wr in itertools.combinations(range(2,p),n-1):   # W ∋ 0,1 (normalisation affine des temps)
            W=set((0,1)+Wr); tested+=1
            L=[]
            for s in range(1,p):
                for a in range(p):
                    D={((v-a)*inv(s))%p for v in V}
                    if D<=W: L.append((s,a))
            def cross(Y,Z): return ((Z[1]-Y[1])*inv(Y[0]-Z[0]))%p
            bad={}
            for i,j in itertools.combinations(range(len(L)),2):
                if L[i][0]!=L[j][0]:
                    t=cross(L[i],L[j])
                    if t not in W: bad[(i,j)]=t
            E=list(bad)
            adj=lambda i,j: (min(i,j),max(i,j)) in bad
            for e1,e2,e3 in itertools.combinations(E,3):
                vs=set(e1)|set(e2)|set(e3)
                if len(vs)<6: continue
                if len({bad[e1],bad[e2],bad[e3]})<3: continue
                comps=[e1,e2,e3]; ok=True
                for a_,b_ in itertools.combinations(range(3),2):
                    for x in comps[a_]:
                        for y in comps[b_]:
                            if adj(x,y): ok=False
                if ok:
                    found+=1
                    if found<=3: print(f"  TEMOIN p={p} n={n} V={V} W={sorted(W)} paires={[ (L[a],L[b]) for a,b in comps]} temps={[bad[e] for e in comps]}")
    print(f"p={p} n={n}: {tested} couples (V,W), {found} configurations-obstructions")
for p,n in [(7,2),(7,3),(11,2),(11,3),(13,2),(13,3),(11,4)]:
    run(p,n); sys.stdout.flush()
