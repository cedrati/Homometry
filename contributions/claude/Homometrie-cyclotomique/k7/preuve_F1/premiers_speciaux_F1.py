#!/usr/bin/env python3
"""[D, vérification finie] Transport modulo p des cas spéciaux : pour r, t' spéciaux admissibles et u' = ±d/k
(d ∈ Δ(1,r), k ∈ {1..6}), si Δ(1,r) ≠ u'·Δ(1,t') sur Q, l'égalité modulo p force p | pgcd des num(S_e - S'_e), e = 2,4,...,12
(sommes des puissances paires des classes, invariantes par signe). On liste ces premiers."""
import itertools
from fractions import Fraction as Fr
from collections import Counter
import sympy as sp
exec(open("speciaux_F1.py").read().split("# R' : co")[0])        # KI, KX, Delta, cls, points, canonZ
src = open("speciaux_F1.py").read()
# reconstitue la liste des rapports spéciaux admissibles en réexécutant la partie calcul de S
ns = {}
exec(src.split("res = []")[0], ns)
S = [t for t in ns["S"]]
adm = []
for t in S:
    A, B = points(Fr(1), t)
    if len(A) == 7 and len(B) == 7 and canonZ(A) != canonZ(B): adm.append(t)
def sums(M, e): return sum(x**e for x in M)
bad = set(); ntests = 0
for r in adm:
    M1 = [abs(x) for x in Delta(Fr(1), r)]
    for tp in adm:
        for dval in set(M1):
            for k in range(1, 7):
                for s in (1, -1):
                    U = s*Fr(dval, k)
                    M2 = [abs(U*x) for x in Delta(Fr(1), tp)]
                    if Counter(M1) == Counter(M2): continue
                    ntests += 1
                    g = 0
                    for e in (2, 4, 6, 8, 10, 12):
                        diff = sums(M1, e) - sums(M2, e)
                        # numérateur, dénominateurs (puissances de petits entiers) écartés : on ne garde que p > 13
                        g = sp.gcd(g, abs(diff.numerator))
                    if g == 0: print("   égalité des 6 sommes sans égalité de multiensembles :", r, tp, U)
                    else:
                        for q in sp.factorint(g): bad.add(q)
print(f"cas testés : {ntests} ; premiers possibles d'égalité accidentelle modulo p : {sorted(bad)}")
print("maximum :", max(bad) if bad else None)
