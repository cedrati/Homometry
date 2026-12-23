#!/usr/bin/env python3
"""[D, vérification finie] Premiers p où B(1,c) ≡ εA(1,c)+t (mod p) pourrait avoir des solutions c sans
analogue sur Q : pour chaque bijection, système linéaire en (t, c) ; on relève les premiers divisant les facteurs
invariants de la matrice augmentée (solutions modulo p non relevables)."""
import itertools, sympy as sp
from sympy.matrices.normalforms import smith_normal_form
A = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]
B = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
bad = set()
for eps in (1, -1):
    for perm in itertools.permutations(range(7)):
        rows = [[1, eps*A[i][1] - B[perm[i]][1], B[perm[i]][0] - eps*A[i][0]] for i in range(7)]
        M = sp.Matrix(rows)
        for i in range(3):
            d = abs(int(smith_normal_form(M, domain=sp.ZZ)[i, i])) if i < 3 else 0
            if d > 1:
                for q in sp.factorint(d): bad.add(q)
print("premiers où la trivialité modulo p peut différer de Q :", sorted(bad))
