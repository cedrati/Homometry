#!/usr/bin/env python3
"""Vérificateur AUTONOME des certificats I = I_{≤2} (n'importe aucun autre script du dépôt ; bibliothèque standard seulement).
Pour chaque cas : (1) relit A, B et la base de ker Φ (cas_90.json) ; (2) vérifie Φ·base = 0 et dim = 2k − rang Φ (rang recalculé ici) ;
(3) recalcule les signatures et les polynômes P_{ℓ,q}|_T par développement direct ; (4) développe Σ c·μ·Q_j et compare à P_{ℓ,q} ;
(5) vérifie la COMPLÉTUDE : chaque P_{ℓ,q}|_T non nul (q ≥ 3) a un certificat, et la liste des quadriques est la bonne.
Code de sortie 1 si une vérification échoue."""
import json, gzip, itertools, sys
from fractions import Fraction as F
from collections import defaultdict, Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
def rang(M):
    M = [r[:] for r in M]; rg = 0; nc = len(M[0]) if M else 0
    for c in range(nc):
        p = next((i for i in range(rg, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[rg], M[p] = M[p], M[rg]
        for i in range(len(M)):
            if i != rg and M[i][c] != 0:
                f = M[i][c] / M[rg][c]; M[i] = [a - f*b for a, b in zip(M[i], M[rg])]
        rg += 1
    return rg
def pmul(P, Q):
    R = defaultdict(F)
    for a, x in P.items():
        for b, y in Q.items(): R[tuple(sorted(a + b))] += x * y
    return R
def ppow_lin(s, q):
    P = {(): F(1)}; L = {(i,): F(v) for i, v in enumerate(s) if v != 0}
    for _ in range(q): P = pmul(P, L)
    return P
def nettoie(P): return {m: c for m, c in P.items() if c != 0}
cas = {c["nom"]: c for c in json.load(open(ICI / "cas_90.json"))}
certs = json.load(gzip.open(ICI / "certificats_quadratiques.json.gz", "rt", encoding="utf-8"))["cas"]
echecs = 0; nb = 0
for ce in certs:
    c = cas[ce["cas"]]; A, B = c["A"], c["B"]; k = len(A); base = [[F(x) for x in v] for v in c["base_ker_Phi"]]; r = len(base)
    L = sorted({b - a for a, b in itertools.combinations(A, 2)}); col = {l: i for i, l in enumerate(L)}
    Phi = [[F(0)]*(2*k) for _ in L]
    for i, j in itertools.combinations(range(k), 2):
        Phi[col[A[j]-A[i]]][j] += 1; Phi[col[A[j]-A[i]]][i] -= 1; Phi[col[B[j]-B[i]]][k+j] -= 1; Phi[col[B[j]-B[i]]][k+i] += 1
    ok = all(sum(row[x]*v[x] for x in range(2*k)) == 0 for row in Phi for v in base) and rang(base) == r == 2*k - rang(Phi)
    sA = defaultdict(list); sB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2):
        sA[A[j]-A[i]].append(tuple(v[j] - v[i] for v in base)); sB[B[j]-B[i]].append(tuple(v[k+j] - v[k+i] for v in base))
    def Ppoly(l, q):
        P = defaultdict(F)
        for s in sA[l]:
            for m, x in ppow_lin(s, q).items(): P[m] += x
        for s in sB[l]:
            for m, x in ppow_lin(s, q).items(): P[m] -= x
        return nettoie(P)
    quad_classes = [qd["classe"] for qd in ce["quadriques"]]; Q = [Ppoly(l, 2) for l in quad_classes]
    for g in ce["certificats"]:
        tot = defaultdict(F)
        for j, mu, cf in g["termes"]:
            for m, x in pmul(Q[j], {tuple(mu): F(1)}).items(): tot[m] += F(cf) * x
        ok_g = nettoie(tot) == Ppoly(g["classe"], g["q"]); nb += 1
        if not ok_g: echecs += 1; print("ÉCHEC", ce["cas"], g["classe"], g["q"])
    attendus = {(l, q) for l in L for q in range(3, len(sA[l]) + 1) if Counter(sA[l]) != Counter(sB[l]) and Ppoly(l, q)}
    fournis = {(g["classe"], g["q"]) for g in ce["certificats"]}
    if attendus != fournis: echecs += 1; print("ÉCHEC complétude", ce["cas"], sorted(attendus ^ fournis))
    quad_attendues = [l for l in L if Counter(sA[l]) != Counter(sB[l]) and len(sA[l]) >= 2 and Ppoly(l, 2)]
    if quad_attendues != quad_classes: echecs += 1; print("ÉCHEC liste des quadriques", ce["cas"])
    if not ok: echecs += 1; print("ÉCHEC base", ce["cas"])
print(f"certificats vérifiés : {nb} ; échecs : {echecs}"); sys.exit(1 if echecs else 0)
