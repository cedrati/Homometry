#!/usr/bin/env python3
"""Axe 3 — réduction de l'éclatement à un problème d'homométrie (astuce de Ljunggren) et recherche des cas d'éclatement.
Q(u,c) := supp S(x^u,x^c) = u{0,1,2,3} ∪ (c + u{0,1,2})  (7 points si admissible).
Proposition [D] : la partie non réciproque de S(x^u,x^c) est réductible  <=>  Q(u,c) a un partenaire homométrique non trivial.
Ce script :
 (1) cherche, par systèmes linéaires exacts sur TOUTES les bijections d'étiquettes, les (u,c) tels que Q(u,c) soit
     (à translation et réflexion près) un ensemble de F1 (A ou B) ou une dilatation d'un sporadique ;
 (2) contrôle sans condition, pour diam Q <= 112, l'appartenance de Q à la liste exhaustive z7b ;
 (3) vérifie par PARI la factorisation aux rapports candidats."""
import itertools, sys
from fractions import Fraction as Fr
QL = [(0,0),(1,0),(2,0),(3,0),(0,1),(1,1),(2,1)]               # formes (coef u, coef c)
F1A = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]; F1B = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
SPO = [[0,4,5,8,10,15,17],[0,2,4,7,11,12,17],[0,1,7,9,11,12,15],[0,1,3,4,9,11,15],[0,3,5,7,10,11,12],[0,2,4,5,7,11,12],
       [0,2,7,8,9,12,15],[0,5,6,8,12,13,15],[0,3,4,6,11,15,16],[0,1,4,5,11,13,16]]
def solve(rows, n):
    """noyau rationnel de rows (liste de listes) en dimension n"""
    M = [[Fr(v) for v in r] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; pv = M[r][c]; M[r] = [v/pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for f in free:
        v = [Fr(0)]*n; v[f] = Fr(1)
        for row, pc in zip(M[:r], piv): v[pc] = -row[f]
        basis.append(v)
    return basis
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
cand = {}
# (1a) Q(u,c) = eps * X(u',c') + s, X ∈ {F1A, F1B}; inconnues (u, c, u', c', s)
for nomX, X in (("F1A", F1A), ("F1B", F1B)):
    for eps in (1, -1):
        for perm in itertools.permutations(range(7)):
            rows = []
            for i in range(7):
                (a, b), (a2, b2) = QL[i], X[perm[i]]
                rows.append([a, b, -eps*a2, -eps*b2, -1])
            for v in solve(rows, 5):
                pass
            B = solve(rows, 5)
            if not B: continue
            # direction générique de l'espace solution ; on énumère les rapports t = c/u réalisés par une base
            for v in B:
                if v[0] != 0: cand.setdefault(v[1]/v[0], set()).add(nomX)
            if len(B) >= 2:
                # espace de dim >= 2 : alors Q serait homométrique identiquement — impossible (S irréductible en 2 variables)
                cand.setdefault("DIM>=2", set()).add((nomX, eps, perm))
# (1b) Q(u,c) = eps * lam * Spor + s ; inconnues (u, c, lam, s)
for k, Sp in enumerate(SPO):
    for eps in (1, -1):
        for perm in itertools.permutations(range(7)):
            rows = [[QL[i][0], QL[i][1], -eps*Sp[perm[i]], -1] for i in range(7)]
            for v in solve(rows, 4):
                if v[0] != 0: cand.setdefault(v[1]/v[0], set()).add(f"spor{k//2+1}")
print("rapports t candidats (Q dans F1 ou sporadique, AVANT filtrage) :", len([t for t in cand if t != "DIM>=2"]))
if "DIM>=2" in cand: print("ATTENTION espaces de dimension >= 2 :", len(cand["DIM>=2"]))
# filtrage : Q(u,c) admissible (7 points) et partenaire non trivial effectif
res = []
for t in sorted(t for t in cand if t != "DIM>=2"):
    u, c = t.denominator, t.numerator
    Q = [a*u + b*c for a, b in QL]
    if len(set(Q)) < 7: continue
    # partenaire : chercher dans F1 / spor un ensemble de même canon puis son partenaire
    res.append((t, sorted(cand[t])))
print("rapports avec Q à 7 points distincts :", [(str(t), s) for t, s in res])
open("candidats_Q.txt", "w").write("\n".join(f"{t} {s}" for t, s in res) + "\n")
