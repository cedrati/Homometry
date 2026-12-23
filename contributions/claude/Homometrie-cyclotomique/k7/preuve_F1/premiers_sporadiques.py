#!/usr/bin/env python3
"""[D, vérification finie] Les 5 formes sporadiques donnent, pour p hors d'un ensemble fini, 5 orbites multiplicatives
complètes ((p-1)/2 paires chacune), distinctes entre elles et des images de F1. Méthode : profils de multiplicités
non génériques => comparaison seulement avec F1 aux rapports spéciaux ; égalité modulo p de multiensembles de classes ±
=> p | pgcd des différences des sommes de puissances paires (e = 2..12)."""
import itertools, sympy as sp
from fractions import Fraction as Fr
from collections import Counter
ns = {}; src = open("speciaux_F1.py").read(); exec(src.split("res = []")[0], ns)
Delta, points, canonZ, S = ns["Delta"], ns["points"], ns["canonZ"], ns["S"]
adm = [t for t in S if len(points(Fr(1), t)[0]) == 7 and len(points(Fr(1), t)[1]) == 7 and canonZ(points(Fr(1), t)[0]) != canonZ(points(Fr(1), t)[1])]
RIG = [[0,4,5,8,10,15,17],[0,1,7,9,11,12,15],[0,3,5,7,10,11,12],[0,2,7,8,9,12,15],[0,3,4,6,11,15,16]]
dl = lambda A: [Fr(abs(x - y)) for x, y in itertools.combinations(A, 2)]
def gcd_bad(M1, M2):
    g = 0
    for e in (2, 4, 6, 8, 10, 12):
        g = sp.gcd(g, abs((sum(x**e for x in M1) - sum(x**e for x in M2)).numerator))
    return g
bad = set(); zero = []
for i, s in enumerate(RIG):
    M1 = dl(s)
    # (i) contre F1 aux rapports spéciaux : u' = ±d/k
    for tp in adm:
        for d in set(M1):
            for k in range(1, 7):
                U = Fr(d, k)
                M2 = [abs(U*x) for x in Delta(Fr(1), tp)]
                g = gcd_bad(M1, M2)
                if g == 0: zero.append(("F1", i, tp, U))
                else: bad |= set(sp.factorint(g))
    # (ii) contre les dilatées des sporadiques (u' = ±d/d', hors u' = ±1 pour j = i)
    for j, s2 in enumerate(RIG):
        M2b = dl(s2)
        for d in set(M1):
            for d2 in set(M2b):
                U = Fr(d, d2)
                if i == j and U == 1: continue
                M2 = [U*x for x in M2b]
                g = gcd_bad(M1, M2)
                if g == 0: zero.append(("spor", i, j, U))
                else: bad |= set(sp.factorint(g))
print("égalités exactes inattendues :", zero[:5], len(zero))
print("premiers où une coïncidence modulo p reste possible :", sorted(bad), "; max =", max(bad))
