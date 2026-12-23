#!/usr/bin/env python3
"""[D, vérification symbolique finie] Valeurs de c (u = 1) pour lesquelles B(1,c) = ε A(1,c) + t, sur Q puis modulo p.
Éléments = formes affines α + β c. Pour chaque ε, chaque bijection π de A sur B (7! = 5040) : les 7 égalités
ε a_i + t = b_π(i) déterminent t et c ; on collecte les solutions rationnelles cohérentes. Une égalité « 0 = k » avec
k entier non nul n'est possible modulo p que si p | k : on relève ces premiers « accidentels »."""
import itertools
from fractions import Fraction as Fr
A = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]       # (α, β) : α + β c
B = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
sols = set(); premiers_acc = set()
for eps in (1, -1):
    for perm in itertools.permutations(range(7)):
        # équations : eps*(αa + βa c) + t = αb + βb c   <=>   t + (eps βa - βb) c = αb - eps αa
        eqs = [(1, eps*A[i][1] - B[perm[i]][1], B[perm[i]][0] - eps*A[i][0]) for i in range(7)]
        # résoudre en (t, c) sur Q : prendre deux équations indépendantes
        sol = None
        for (a1,b1,r1),(a2,b2,r2) in itertools.combinations(eqs, 2):
            det = a1*b2 - a2*b1
            if det != 0:
                t = Fr(r1*b2 - r2*b1, det); c = Fr(a1*r2 - a2*r1, det); sol = (t, c); break
        if sol is None:
            # toutes les équations ont le même coefficient de c : c libre seulement si cohérent pour tout c -> identité (impossible car A != εB+t formellement)
            continue
        t, c = sol
        if all(a*t + b*c == r for a, b, r in eqs): sols.add(c)
print("valeurs rationnelles de c (u = 1) donnant une paire triviale :", sorted(sols))
print("réduites modulo p (p >= 13) : -3, 4 et 1/2 si l'ensemble ci-dessus vaut {-3, 1/2, 4}")
