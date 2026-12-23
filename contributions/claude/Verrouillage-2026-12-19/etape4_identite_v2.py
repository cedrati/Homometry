#!/usr/bin/env python3
"""Vérification de l'étape 4 (identité P_U P_U^∨ = P_V P_V^∨ dans Z[Λ]) pour TOUS les appariements réalisés de :
F1 générique (1,13), F1 spécial t=7 (3456 appariements), sporadique S3 (1728). Arithmétique exacte : polynômes de
Laurent multivariés en dictionnaires {exposant (tuple d'entiers): coefficient}. Exposants = coordonnées des formes
ℓ_i, m_j dans une base entière du noyau (base de Λ non nécessaire : l'identité est testée dans Z[Z^r] ⊇ Z[Λ], et
Z[Λ] -> Z[Z^r] est injectif, donc l'identité dans Z[Z^r] équivaut à l'identité dans Z[Λ])."""
# v2 (verrouillage) : chemins relatifs (dossier deps/), aucune dépendance à l'environnement de travail.
from pathlib import Path as _P
DEPS = _P(__file__).resolve().parent / 'deps'

import itertools, sys
from collections import defaultdict, Counter
from fractions import Fraction as Fr
src = open(DEPS / 'noyau_theta.py').read().split('if __name__ == "__main__":')[0]; NT = {}; exec(src, NT)
def lcm(a, b):
    from math import gcd; return a*b//gcd(a, b)
def integer_basis(N):
    out = []
    for v in N:
        L = 1
        for x in v: L = lcm(L, x.denominator)
        out.append([int(x*L) for x in v])
    return out
def test(A, B, nom):
    k = len(A); ok = 0; tot = 0
    for rows in NT["noyaux_sigma"](A, B):
        N = NT["nullspace"](rows, 2*k); K = integer_basis(N)       # colonnes = vecteurs de base ; forme i = (K[j][i])_j
        r = len(K)
        forms = [tuple(K[j][i] for j in range(r)) for i in range(2*k)]
        lA, mB = forms[:k], forms[k:]
        def auto(F):
            c = Counter()
            for p in F:
                for q in F: c[tuple(x - y for x, y in zip(p, q))] += 1
            return c
        tot += 1; ok += (auto(lA) == auto(mB))
    print(f"{nom:28s} appariements réalisés = {tot} ; identité exacte vérifiée pour {ok}")
F1 = lambda u, c: (sorted([0, u, 3*u, 6*u, c, c+u, c+5*u]), sorted([0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u]))
test(*F1(1, 13), "F1 (1,13)")
test(*F1(1, 7), "F1 spécial t=7")
test([0,3,5,7,10,11,12], [0,2,4,5,7,11,12], "sporadique S3")
