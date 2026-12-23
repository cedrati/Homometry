#!/usr/bin/env python3
"""[Calc] Dimension de la famille de déformation d'une paire homométrique (A,B) de Z :
pour chaque appariement sigma des différences positives (a_j-a_i <-> ±(b_l-b_k) de même valeur), M_sigma x = 0 sur
Q^14 ; dim ker M_sigma = 2 (translations de A et B) + rang de la famille (dilatation incluse).
On retourne max_sigma dim ker - 2 = nombre de paramètres (1 = rigide/sporadique, 2 = famille type F1)."""
import itertools, sympy as sp
from collections import defaultdict
def famille(A, B):
    k = len(A)
    dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2):
        dA[A[j]-A[i]].append((i, j)); dB[B[j]-B[i]].append((i, j))
    assert {d: len(v) for d, v in dA.items()} == {d: len(v) for d, v in dB.items()}
    keys = sorted(dA); best = 0; nsig = 0
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in keys]):
        rows = []
        for d, pb in zip(keys, perms):
            for (i, j), (kk, l) in zip(dA[d], pb):
                r = [0]*(2*k); r[j] += 1; r[i] -= 1; r[k+l] -= 1; r[k+kk] += 1; rows.append(r)
        nsig += 1
        best = max(best, 2*k - sp.Matrix(rows).rank())
    return best - 2, nsig
F1 = lambda u, c: (sorted([0, u, 3*u, 6*u, c, c+u, c+5*u]), sorted([0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u]))
SPO = [([0,4,5,8,10,15,17],[0,2,4,7,11,12,17]),([0,1,7,9,11,12,15],[0,1,3,4,9,11,15]),([0,3,5,7,10,11,12],[0,2,4,5,7,11,12]),
       ([0,2,7,8,9,12,15],[0,5,6,8,12,13,15]),([0,3,4,6,11,15,16],[0,1,4,5,11,13,16])]
for u, c in [(1, 13), (2, 23), (3, 50)]:
    print("F1", (u, c), "-> paramètres = %d (appariements testés %d)" % famille(*F1(u, c)))
for A, B in SPO:
    print("sporadique", A, "-> paramètres = %d (appariements testés %d)" % famille(A, B))
