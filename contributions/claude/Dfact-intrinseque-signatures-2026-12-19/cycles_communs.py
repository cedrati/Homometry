#!/usr/bin/env python3
"""Espaces de cycles communs (piste ChatGPT, PR #37) — reproduction indépendante ET description intrinsèque.
W_σ = ker(M_σ^T) ⊂ Q^21 (arêtes de A, étiquettes croissantes) ; W_commun = ∩_σ W_σ ; W_somme = Σ_σ W_σ.
Lemme (forme intrinsèque) [D] : tous les appariements « même longueur » sont réalisés (∏ m_d! bijections) ; si λ ∈ W_commun
et e, e' sont deux arêtes de même longueur, la transposition de leurs images f, f' donne (λ_e - λ_e')(∂f - ∂f') = 0 avec
∂f ≠ ∂f', donc λ_e = λ_e'. Ainsi λ = g∘longueur, et
   W_commun ≅ { g : L -> Q  |  Σ_{e∋v} ±g(len e) = 0 en chaque sommet v de A, et de même en chaque sommet de B },
où L = ensemble des longueurs distinctes et ± = +1 si v est l'extrémité supérieure de e. (En 1D, avec ω_e = g(len e)/len e,
c'est exactement une « contrainte d'équilibre » (stress) Σ_j ω_ij (p_j - p_i) = 0 commune à A et B, de poids fonction de
la seule longueur.) Conséquences [D] : W_commun ne dépend que de (A,B) à translation, réflexion, dilatation et échange
A <-> B près ; dim W_commun = |L| - rang([N_A ; N_B]).
Calculs : (1) dim W_commun par intersection directe (rang de l'empilement des M_σ^T, tous σ) ; (2) par la forme
intrinsèque ; (3) dim W_somme ; (4) supports minimaux (circuits du sous-espace W_commun ⊂ Q^L), tailles en ARÊTES ;
(5) invariance : recalcul avec (B,A), (D-A, D-B) et (2A, 2B)."""
import json, itertools, math, random, sys
from fractions import Fraction as Fr
from collections import defaultdict, Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "dapp_independant.py").read_text().split("# ------------------------------------------------------------------ D_fact")[0])
def rref(rows, n):
    M = [[Fr(v) for v in r] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; pv = M[r][c]; M[r] = [v / pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    return M[:r], piv
def direct(A, B):
    k = len(A); dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2): dA[A[j]-A[i]].append((i, j)); dB[B[j]-B[i]].append((i, j))
    cles = sorted(dA); aretes = [e for d in cles for e in dA[d]]; idx = {e: n for n, e in enumerate(aretes)}
    pile = []; somme = []
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in cles]):
        M = []
        for d, pb in zip(cles, perms):
            for (i, j), (kk, l) in zip(dA[d], pb):
                r = [0]*(2*k); r[j] += 1; r[i] -= 1; r[k+l] -= 1; r[k+kk] += 1; M.append((idx[(i, j)], r))
        M.sort(); Mt = [[M[e][1][c] for e in range(21)] for c in range(2*k)]     # M_σ^T : 14 x 21 (colonnes = arêtes de A)
        pile.extend(Mt)
        # W_σ = ker(M_σ^T) : base -> contribution à W_somme
        R, piv = rref(Mt, 21)
        for f in [c for c in range(21) if c not in piv]:
            v = [Fr(0)]*21; v[f] = Fr(1)
            for row, pc in zip(R, piv): v[pc] = -row[f]
            somme.append(v)
    dim_commun = 21 - rang_entier(pile)
    dim_somme = len(rref(somme, 21)[0])
    return dim_commun, dim_somme
def intrinseque(A, B):
    L = sorted({b - a for a, b in itertools.combinations(A, 2)}); col = {l: n for n, l in enumerate(L)}
    N = []
    for X in (A, B):
        for v in range(7):
            row = [0]*len(L)
            for i, j in itertools.combinations(range(7), 2):
                if v == j: row[col[X[j]-X[i]]] += 1
                if v == i: row[col[X[j]-X[i]]] -= 1
            N.append(row)
    R, piv = rref(N, len(L)); base = []
    for f in [c for c in range(len(L)) if c not in piv]:
        v = [Fr(0)]*len(L); v[f] = Fr(1)
        for row, pc in zip(R, piv): v[pc] = -row[f]
        base.append(v)
    mult = Counter(b - a for a, b in itertools.combinations(A, 2))
    return L, base, mult
def circuits(L, base):
    """supports minimaux des vecteurs non nuls de vect(base) ⊂ Q^L (cocircuits de la matrice des colonnes)"""
    d = len(base); n = len(L)
    if d == 0: return []
    cols = [[base[i][c] for i in range(d)] for c in range(n)]
    sup = set()
    for H in itertools.combinations(range(n), d - 1):
        sub = [cols[c] for c in H]
        if d > 1 and len(rref(sub, d)[0]) != d - 1: continue
        # vecteur y (coefficients sur la base) orthogonal aux colonnes de H : noyau de la matrice |H| x d
        R, piv = rref(sub, d) if d > 1 else ([], [])
        free = [c for c in range(d) if c not in piv]
        if len(free) != 1: continue
        y = [Fr(0)]*d; y[free[0]] = Fr(1)
        for row, pc in zip(R, piv): y[pc] = -row[free[0]]
        v = [sum(y[i] * base[i][c] for i in range(d)) for c in range(n)]
        sup.add(frozenset(c for c in range(n) if v[c] != 0))
    mins = [s for s in sup if s and not any(t < s for t in sup if t)]
    return mins
def profil(A, B):
    L, base, mult = intrinseque(A, B)
    C = circuits(L, base)
    tailles = sorted(sum(mult[L[c]] for c in s) for s in C)
    return len(base), Counter(tailles), sorted((sorted(L[c] for c in s) for s in C), key=lambda v: (len(v), v))
if __name__ == "__main__":
    f34 = json.load(open(ICI / "fibres_ambigues_k7_D26_45.json"))["fibres"]
    res = []
    for idx, f in enumerate(f34):
        A, B = sorted(f["representatives"][0]), sorted(f["representatives"][1]); D = max(A)
        dc, ds = direct(A, B); di, prof, sups = profil(A, B)
        inv = {profil(B, A)[:2] == (di, prof), profil(sorted(D - a for a in A), sorted(D - b for b in B))[:2] == (di, prof),
               profil([2*a for a in A], [2*b for b in B])[:2] == (di, prof)}
        res.append(dict(indice0=idx, indice1=idx + 1, A=A, B=B, dim_commun_direct=dc, dim_commun_intrinseque=di, dim_somme=ds,
                        profil_supports_minimaux_aretes=dict(sorted(prof.items())), supports_minimaux_en_longueurs=sups,
                        invariance_echange_reflexion_dilatation=(inv == {True})))
        print(f"{idx+1:3d} A={A} dimW_commun direct={dc} intrinsèque={di} dimW_somme={ds} supports min (arêtes)={dict(sorted(prof.items()))} invariant={inv == {True}}", flush=True)
    Path("resultats_cycles_communs_109.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
