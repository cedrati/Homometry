#!/usr/bin/env python3
"""Audit indépendant du cas k = 8 (et du second cas k = 8), avec sympy (arithmétique rationnelle exacte de sympy,
aucune routine d'algèbre linéaire commune avec branches.py) : classes et multiplicités, Φ (rang, base du noyau),
signatures par classe, et certificats matriciels des deux branches (M_σ, rang, base de K_σ), de leur intersection et de leur somme.
Les témoins σ sont lus dans certificats_k8.json (produits par branches.py) puis REVÉRIFIÉS ici : bijection respectant les
longueurs, rang exact de M_σ, M_σ·base = 0."""
import itertools, json, sys
from collections import Counter, defaultdict
from pathlib import Path
import sympy as sp
ICI = Path(__file__).resolve().parent
def M_sigma(A, B, sig):
    k = len(A); rows = []
    for (i, j), (kk, l) in sig:
        assert A[j] - A[i] == B[l] - B[kk] > 0
        r = [0]*(2*k); r[j] += 1; r[i] -= 1; r[k+l] -= 1; r[k+kk] += 1; rows.append(r)
    ea = sorted(tuple(e) for e, f in sig); eb = sorted(tuple(f) for e, f in sig)
    assert ea == eb == sorted(itertools.combinations(range(k), 2)), "σ n'est pas une bijection des arêtes"
    return sp.Matrix(rows)
def Phi(A, B):
    k = len(A); L = sorted({b - a for a, b in itertools.combinations(A, 2)}); col = {l: x for x, l in enumerate(L)}
    P = sp.zeros(len(L), 2*k)
    for i, j in itertools.combinations(range(k), 2):
        P[col[A[j]-A[i]], j] += 1; P[col[A[j]-A[i]], i] -= 1; P[col[B[j]-B[i]], k+j] -= 1; P[col[B[j]-B[i]], k+i] += 1
    return L, P
def esp(vecs): return sp.Matrix.hstack(*vecs) if vecs else None
def dim(vecs): return 0 if not vecs else esp(vecs).rank()
def inter(U, V):
    """U ∩ V par résolution exacte de U a = V b"""
    if not U or not V: return []
    N = sp.Matrix.hstack(esp(U), -esp(V)).nullspace()
    return [esp(U) * n[:len(U), :] for n in N]
cert = json.load(open(ICI / "certificats_k8.json")); sortie = []
for c in cert:
    A, B = c["A"], c["B"]; k = len(A); L, P = Phi(A, B); KPhi = P.nullspace()
    mult = Counter(b - a for a, b in itertools.combinations(A, 2)); assert mult == Counter(b - a for a, b in itertools.combinations(B, 2))
    sig_cl = defaultdict(lambda: [[], []])
    for i, j in itertools.combinations(range(k), 2):
        sig_cl[A[j]-A[i]][0].append(tuple(KPhi[t][j] - KPhi[t][i] for t in range(len(KPhi))))
        sig_cl[B[j]-B[i]][1].append(tuple(KPhi[t][k+j] - KPhi[t][k+i] for t in range(len(KPhi))))
    fautives = [l for l in L if Counter(sig_cl[l][0]) != Counter(sig_cl[l][1])]
    Ks = []; rangs = []
    for s in c["temoins_sigma"]:
        M = M_sigma(A, B, s); K = M.nullspace(); assert all((M * v).is_zero_matrix for v in K)
        assert all((P * v).is_zero_matrix for v in K), "K_σ ⊄ ker Φ"
        Ks.append(K); rangs.append(M.rank())
    I = inter(Ks[0], Ks[1]); S = Ks[0] + Ks[1]
    T3 = [sp.Matrix([1]*k + [0]*k), sp.Matrix([0]*k + [1]*k), sp.Matrix(A + B)]
    T3_dans_I = dim(I + T3) == dim(I)
    r = dict(A=A, B=B, longueurs_multiplicites={str(l): mult[l] for l in L}, nb_longueurs=len(L), rang_Phi=P.rank(), dim_ker_Phi=len(KPhi),
             c=len(L) - P.rank(), classes_fautives=fautives, rangs_M_sigma=rangs, dims_K_sigma=[len(K) for K in Ks],
             dim_intersection=dim(I), dim_somme=dim(S), somme_egale_ker_Phi=(dim(S) == len(KPhi) and dim(S + KPhi) == len(KPhi)),
             intersection_egale_T3=(dim(I) == 3 and T3_dans_I),
             base_ker_Phi=[[str(x) for x in v] for v in KPhi], bases_K_sigma=[[[str(x) for x in v] for v in K] for K in Ks],
             signatures_par_classe={str(l): {"A": [list(map(str, s)) for s in sig_cl[l][0]], "B": [list(map(str, s)) for s in sig_cl[l][1]]} for l in L})
    sortie.append(r)
    print(f"A={A} B={B} : |L|={r['nb_longueurs']} c={r['c']} rang Φ={r['rang_Phi']} dim ker Φ={r['dim_ker_Phi']} classes fautives={fautives}")
    print(f"   rangs M_σ1, M_σ2 = {rangs} ; dim K_σ = {r['dims_K_sigma']} ; dim(K1∩K2) = {r['dim_intersection']} ; dim(K1+K2) = {r['dim_somme']} ;"
          f" K1+K2 = ker Φ : {r['somme_egale_ker_Phi']} ; K1∩K2 = <1_A,1_B,(A,B)> : {r['intersection_egale_T3']}")
Path("resultats_audit_k8_sympy.json").write_text(json.dumps(sortie, ensure_ascii=False, indent=1))
