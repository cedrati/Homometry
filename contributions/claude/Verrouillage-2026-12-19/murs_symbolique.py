#!/usr/bin/env python3
"""Point 2 — Énumération SYMBOLIQUE EXACTE des murs de F1 sur la droite des rapports t = c/u (u = 1).
Formes : ℓ_ij(t) = (α_j - α_i) + (β_j - β_i) t pour les 21 paires i<j des étiquettes de A (et, en contrôle, de B).
Équations : |ℓ_p(t)| = |ℓ_q(t)|  <=>  ℓ_p(t) = ℓ_q(t)  ou  ℓ_p(t) = -ℓ_q(t)  (p ≠ q), et annulations ℓ_p(t) = 0.
Chaque équation est affine en t : (a) identiquement vraie, (b) sans solution, (c) une solution unique.
Mur := t où le préordre des |ℓ_p| diffère de celui d'un voisinage épointé.
Lemme [D] : l'ensemble des murs est EXACTEMENT l'ensemble des solutions uniques (c) :
  - en une solution (c), une égalité (ou annulation) non identique est vraie en t et fausse sur un voisinage épointé ;
  - hors des solutions (c), seules les égalités identiques (a) sont vraies, sur un voisinage ; et l'ordre strict entre
    deux formes non identiquement égales en |.| ne peut changer qu'en passant par une égalité (valeurs intermédiaires).
Sortie : classification de chaque équation, liste des murs, et contrôle B (même ensemble de murs attendu)."""
import itertools
from fractions import Fraction as Fr
from collections import defaultdict
from pathlib import Path
LA = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]; LB = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
def formes(L): return [((L[j][0]-L[i][0]), (L[j][1]-L[i][1])) for i, j in itertools.combinations(range(7), 2)]
def murs(L, verbose=False):
    F = formes(L); sol = defaultdict(list); cnt = {"identique": 0, "impossible": 0, "unique": 0}
    eqs = []
    for p, q in itertools.combinations(range(21), 2):
        for s in (1, -1):
            eqs.append((F[p][0] - s*F[q][0], F[p][1] - s*F[q][1], f"|ℓ{p}|=|ℓ{q}| (signe {s:+d})"))
    for p in range(21): eqs.append((F[p][0], F[p][1], f"ℓ{p}=0"))
    for a, b, nom in eqs:          # a + b t = 0
        if b == 0: cnt["identique" if a == 0 else "impossible"] += 1
        else: cnt["unique"] += 1; sol[Fr(-a, b)].append(nom)
    return cnt, sol, len(eqs)
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
def statut(t):
    A = [a + b*t for a, b in LA]; B = [a + b*t for a, b in LB]
    if len(set(A)) < 7 or len(set(B)) < 7: return "collision"
    return "triviale" if canon(A) == canon(B) else "admissible"
cntA, solA, nA = murs(LA); cntB, solB, nB = murs(LB)
lignes = [f"Équations (A) : {nA} = 2·C(21,2) + 21 ; identiques : {cntA['identique']} ; impossibles : {cntA['impossible']} ; solution unique : {cntA['unique']}",
          f"MURS (A) : {len(solA)} valeurs distinctes", ""]
for t in sorted(solA):
    lignes.append(f"  t = {str(t):6s} [{statut(t):10s}] équations satisfaites : {len(solA[t])}")
lignes += ["", f"Contrôle B : {len(solB)} murs ; ensemble identique à A : {set(solA) == set(solB)}",
           f"Répartition : admissibles {sum(statut(t)=='admissible' for t in solA)}, collisions {sum(statut(t)=='collision' for t in solA)}, triviaux {sum(statut(t)=='triviale' for t in solA)}"]
Path("sortie_murs_symbolique.txt").write_text("\n".join(lignes) + "\n"); print("\n".join(lignes))
