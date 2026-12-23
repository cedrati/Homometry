#!/usr/bin/env python3
"""Axe 4 — invariant plus fin que la dimension : dimension de l'espace tangent de Zariski de la variété d'homométrie
étiquetée en un point (A,B). Variété définie par les 21 équations p_k(A) - p_k(B) = 0, p_k = Σ_{i<j} (a_j-a_i)^{2k},
k = 1..21 (les 21 sommes de puissances paires déterminent le multiensemble des |différences| : Newton).
Espace tangent = noyau de la jacobienne (21 x 14) au point ; on compare sa dimension à la dimension réelle locale
(= max dim ker M_sigma, d'après le Lemme 3 / isolement : 4 pour F1, 3 pour les sporadiques).
Calcul EXACT en entiers Python (rang par élimination fraction-free). Un saut = point singulier (ou non réduit)."""
import itertools, json, math, sys
from fractions import Fraction as Fr
def rank(M):
    M = [list(r) for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                a, b = M[i][c], M[r][c]; M[i] = [x*b - y*a for x, y in zip(M[i], M[r])]
                g = math.gcd(*M[i]) or 1; M[i] = [x//g for x in M[i]]
        r += 1
    return r
def jac(A, B, K=21):
    k = len(A); rows = []
    for p in range(1, K+1):
        row = [0]*(2*k)
        for side, X in ((0, A), (1, B)):
            sg = 1 if side == 0 else -1
            for i, j in itertools.combinations(range(k), 2):
                d = X[j] - X[i]; g = 2*p*d**(2*p-1)*sg
                row[side*k + j] += g; row[side*k + i] -= g
        rows.append(row)
    return rows
F1 = lambda u, c: (sorted([0, u, 3*u, 6*u, c, c+u, c+5*u]), sorted([0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u]))
SPO = [([0,4,5,8,10,15,17],[0,2,4,7,11,12,17]),([0,1,7,9,11,12,15],[0,1,3,4,9,11,15]),([0,3,5,7,10,11,12],[0,2,4,5,7,11,12]),
       ([0,2,7,8,9,12,15],[0,5,6,8,12,13,15]),([0,3,4,6,11,15,16],[0,1,4,5,11,13,16])]
KI = (1,1,2,3,3,4,5,5,6); KX = (-6,-5,-3,-2,-1,-1,0,0,1,2,4,5)
R = set()
for kk in KX:
    for m in KI + (0,): R |= {Fr(m - kk), Fr(-m - kk)}
for kk, k2 in itertools.combinations_with_replacement(KX, 2): R.add(Fr(-(kk + k2), 2))
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
cas = [("F1 générique", f"({u},{c})", *F1(u, c)) for u, c in [(1,13),(1,20),(2,29),(3,40),(5,77),(7,100)]]
for t in sorted(R):
    u, c = t.denominator, t.numerator; A, B = F1(u, c)
    if c < 0: m = min(A + B); A = sorted(a - min(A) for a in A); B = sorted(b - min(B) for b in B)
    if len(set(A)) < 7 or len(set(B)) < 7 or canon(A) == canon(B): continue
    cas.append(("F1 spécial", f"t={t}", A, B))
cas += [("sporadique", f"S{i+1}", A, B) for i, (A, B) in enumerate(SPO)]
lignes = []
for typ, nom, A, B in cas:
    A = sorted(A); B = sorted(B)
    dimT = 14 - rank(jac(A, B))
    prof = dict(sorted(__import__('collections').Counter(__import__('collections').Counter(b - a for a, b in itertools.combinations(A, 2)).values()).items()))
    lignes.append(f"{typ:13s} {nom:10s} dim T_Zariski = {dimT:2d}  (profil de multiplicités {prof})")
open("sortie_tangent_zariski.txt", "w").write("\n".join(lignes) + "\n"); print("\n".join(lignes))
