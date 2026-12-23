#!/usr/bin/env python3
"""Géométrie locale des singularités homométriques — moteur exact des branches, SANS énumération des appariements.
Moteur indépendant de la PR #42 (réécrit ; aucune fonction importée).

Principe [D] (rapport §2, Lemme B) : soit (v_1..v_r) une base de ker Φ et s(e) = (δ_e(v_1),...,δ_e(v_r)) ∈ Q^r la signature
de l'arête e. Pour un appariement σ (bijection classe par classe), en coordonnées a ∈ Q^r :
      K_σ = { a : (s(e) - s(σ e))·a = 0  ∀ e } = D_σ^⊥ ,   D_σ = Σ_ℓ D_{σ_ℓ},  D_{σ_ℓ} = vect{ s(e) - s(σ_ℓ e) : len e = ℓ }.
D_σ ne dépend que des restrictions σ_ℓ ; on énumère les m_ℓ! bijections de chaque classe (et non leur produit), on garde les
sous-espaces distincts de chaque classe AVEC leurs effectifs, puis on combine les classes par sommes successives en fusionnant
les sous-espaces égaux (effectifs additionnés). Contrôle : Σ effectifs = Π m_ℓ! (nombre total d'appariements).
Sorties : sous-espaces K_σ distincts (dimension, effectif), branches (= K_σ maximaux pour l'inclusion = composantes
irréductibles du germe réduit), intersections deux à deux, somme, K_+ = Σ_σ K_σ, K_∩, excès tangent et sa décomposition."""
import itertools, json, math, sys
from fractions import Fraction as Fr
from collections import defaultdict, Counter
from pathlib import Path
def rref(rows, n):
    M = [list(r) for r in rows if any(r)]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; pv = M[r][c]; M[r] = [v / pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    return tuple(tuple(x) for x in M[:r])
def noyau(rows, n):
    R = rref(rows, n); piv = [next(c for c in range(n) if row[c] != 0) for row in R]; B = []
    for f in [c for c in range(n) if c not in piv]:
        v = [Fr(0)]*n; v[f] = Fr(1)
        for row, pc in zip(R, piv): v[pc] = -row[f]
        B.append(tuple(v))
    return B
def somme(U, V, n): return rref(list(U) + list(V), n)
def phi(A, B):
    k = len(A); L = sorted({b - a for a, b in itertools.combinations(A, 2)}); col = {l: x for x, l in enumerate(L)}
    P = [[Fr(0)]*(2*k) for _ in L]
    for i, j in itertools.combinations(range(k), 2):
        P[col[A[j]-A[i]]][j] += 1; P[col[A[j]-A[i]]][i] -= 1; P[col[B[j]-B[i]]][k+j] -= 1; P[col[B[j]-B[i]]][k+i] += 1
    return L, P
def analyse(A, B, detail=False):
    k = len(A); n = 2*k; L, P = phi(A, B); base = noyau(P, n); r = len(base)
    eA = defaultdict(list); eB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2):
        eA[A[j]-A[i]].append(tuple(v[j] - v[i] for v in base)); eB[B[j]-B[i]].append(tuple(v[k+j] - v[k+i] for v in base))
    # sous-espaces D distincts par classe
    par_classe = {}; temoins_classe = {}
    for l in L:
        sA, sB = eA[l], eB[l]; cpt = Counter(); tem = {}
        for perm in itertools.permutations(range(len(sB))):
            D = rref([tuple(a - b for a, b in zip(sA[x], sB[perm[x]])) for x in range(len(sA))], r); cpt[D] += 1; tem.setdefault(D, perm)
        par_classe[l] = cpt; temoins_classe[l] = tem
    # combinaison des classes (classes les plus discriminantes d'abord n'est pas nécessaire : fusion exacte)
    courant = Counter({(): 1}); temoin = {(): ()}
    for l in L:
        nouveau = Counter(); ntem = {}
        for D1, c1 in courant.items():
            for D2, c2 in par_classe[l].items():
                S = somme(D1, D2, r) if D2 else D1; nouveau[S] += c1 * c2; ntem.setdefault(S, temoin[D1] + (temoins_classe[l][D2],))
        courant = nouveau; temoin = ntem
    total = sum(courant.values()); attendu = math.prod(math.factorial(len(eA[l])) for l in L)
    assert total == attendu
    Ds = list(courant)                                        # D_σ distincts ; K_σ = D_σ^⊥ (dim r - dim D)
    dimK = {D: r - len(D) for D in Ds}; dmax = max(dimK.values())
    def inclus(D1, D2): return len(somme(D1, D2, r)) == len(D2)      # D1 ⊂ D2  ⇔  K2 ⊂ K1
    minimaux = [D for D in Ds if not any(E != D and inclus(E, D) for E in Ds)]   # D minimaux ⇔ K maximaux (branches)
    maxdim = [D for D in Ds if dimK[D] == dmax]
    inter_D = rref([], r)
    for D in Ds: pass
    # K_+ = Σ K_σ = (∩ D_σ)^⊥ ; ∩ D = (Σ D^⊥)^⊥ calculé dans Q^r
    def perp(D): return noyau(list(D), r) if D else [tuple(Fr(int(i == j)) for j in range(r)) for i in range(r)]
    Kplus = rref([v for D in Ds for v in perp(D)], r); Kinter_D = rref([v for D in Ds for v in D], r)
    branches_dims = sorted((r - len(D) for D in minimaux), reverse=True)
    paires = Counter(); 
    for D1, D2 in itertools.combinations(minimaux, 2): paires[(r - len(D1), r - len(D2), r - len(somme(D1, D2, r)))] += 1
    Ksum_branches = len(rref([v for D in minimaux for v in perp(D)], r))
    # triplet trivial T3 = translations + dilatation commune, exprimé dans la base de ker Φ
    T3 = [[Fr(1)]*k + [Fr(0)]*k, [Fr(0)]*k + [Fr(1)]*k, [Fr(a) for a in A] + [Fr(b) for b in B]]
    Bm = [list(v) for v in base]
    def coords(w):                                           # résout Σ a_i base_i = w
        sol = noyau([[Bm[i][x] for i in range(r)] + [-w[x]] for x in range(n)], r + 1)
        s = [v for v in sol if v[-1] != 0][0]; return tuple(x / s[-1] for x in s[:-1])
    T3c = rref([coords(w) for w in T3], r)
    res = dict(A=A, B=B, k=k, nb_longueurs=len(L), multiplicites=sorted((len(eA[l]) for l in L), reverse=True), rang_Phi=n - r, c=len(L) - (n - r),
               dim_ker_Phi=r, nb_appariements=total, nb_K_distincts=len(Ds), hist_dim_K={str(d): sum(courant[D] for D in Ds if dimK[D] == d) for d in sorted(set(dimK.values()))},
               hist_dim_K_distincts={str(d): sum(1 for D in Ds if dimK[D] == d) for d in sorted(set(dimK.values()))},
               max_dim_K=dmax, d_app=dmax - 2, nb_K_dim_max=len(maxdim), nb_branches=len(minimaux), dims_branches=branches_dims,
               intersections_branches={f"{a},{b}->{c}": v for (a, b, c), v in sorted(paires.items())},
               dim_somme_branches=Ksum_branches, dim_K_plus=len(Kplus), dim_K_inter=r - len(Kinter_D),
               K_inter_egal_T3=(r - len(Kinter_D) == 3 and len(somme(T3c, perp(Kinter_D) if Kinter_D else [], r)) == 3 and all(
                   all(sum(t[i]*d[i] for i in range(r)) == 0 for d in Kinter_D) for t in T3c)),
               exces_total=r - dmax, exces_non_reduit=r - len(Kplus), exces_collision=len(Kplus) - dmax,
               classes_fautives=[l for l in L if Counter(eA[l]) != Counter(eB[l])],
               min_dim_D_par_classe={str(l): min(len(D) for D in par_classe[l]) for l in L if min(len(D) for D in par_classe[l]) > 0})
    # statistiques par classe (pour la recherche de formules combinatoires, §4 du rapport)
    stat = {}
    for l in L:
        Dl = list(par_classe[l]); m0 = min(len(D) for D in Dl)
        mins = [D for D in Dl if not any(E != D and len(somme(E, D, r)) == len(D) for E in Dl)]
        inter_l = r - len(rref([v for D in Dl for v in perp(D)], r))          # dim ∩_{σ_ℓ} D_{σ_ℓ}
        if m0 or inter_l or len(mins) > 1:
            stat[str(l)] = dict(m=len(eA[l]), min_dim_D=m0, dim_inter_D=inter_l, nb_D_minimaux=len(mins), nb_D_distincts=len(Dl),
                                nb_signatures_distinctes_A=len(set(eA[l])), nb_signatures_distinctes_B=len(set(eB[l])))
    res["stat_classes"] = stat
    def inter_tout(Dlist): return r - len(rref([v for D in Dlist for v in perp(D)], r))
    res["somme_classes_dim_inter_D"] = len(rref([v for l in L for v in (noyau([u for D in par_classe[l] for u in perp(D)], r) if any(par_classe[l]) else [])], r)) if r else 0
    res["borne_inf_max_classes"] = max([st["min_dim_D"] for st in stat.values()] + [0])
    res["borne_sup_somme_classes"] = sum(st["min_dim_D"] for st in stat.values())
    res["produit_nb_D_minimaux"] = math.prod(st["nb_D_minimaux"] for st in stat.values()) if stat else 1
    res["lisse"] = (res["exces_total"] == 0)
    res["type"] = ("lisse" if res["lisse"] else "collision pure" if res["exces_non_reduit"] == 0 else
                   "dégénérescence pure (non réduit)" if res["nb_branches"] == 1 and res["exces_collision"] == 0 else "mixte")
    if detail:
        res["base_ker_Phi"] = [[str(x) for x in v] for v in base]
        res["branches_D"] = [[[str(x) for x in row] for row in D] for D in minimaux]
        res["effectifs_branches"] = [courant[D] for D in minimaux]
        # témoin σ par branche : liste de couples (arête de A, arête de B) ; arêtes = couples d'indices (i,j) dans les ensembles triés
        arA = defaultdict(list); arB = defaultdict(list)
        for i, j in itertools.combinations(range(k), 2): arA[A[j]-A[i]].append((i, j)); arB[B[j]-B[i]].append((i, j))
        res["temoins_sigma"] = [[[list(arA[l][x]), list(arB[l][perm[x]])] for l, perm in zip(L, temoin[D]) for x in range(len(perm))] for D in minimaux]
    return res
if __name__ == "__main__":
    for A, B in [([0,1,3,4,7,8,9,13], [0,1,5,6,7,9,10,13]), ([0,1,3,4,7,9,10,14], [0,1,5,7,8,10,11,14])]:
        print(json.dumps(analyse(A, B), ensure_ascii=False))
