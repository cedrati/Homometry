#!/usr/bin/env python3
"""[Calc] Pour chaque classe multiplicative de 6-paires non triviales de Z/p (sortie du balayage), donne le statut
de relèvement (test exact) et la signature idéale de (a) et (b) dans Z[ζ_p]. usage : python3 signatures_k6.py p fichier"""
import sys, itertools
p = int(sys.argv[1]); fichier = sys.argv[2]
sys.argv = [sys.argv[0], str(p), "6"]
import releve_exact as R
from signature_ideaux import signature, fmt
def mclass(A, B):
    best = None
    for m in range(1, p):
        a, b = R.canon([m*x % p for x in A]), R.canon([m*x % p for x in B])
        c = tuple(sorted((a, b)))
        if best is None or c < best: best = c
    return best
classes = set()
for line in open(fichier):
    g = " ".join(line.split()[1:]).split(";")
    forms = [tuple(int(v) for v in s.split()) for s in g]
    for A, B in itertools.combinations(forms, 2): classes.add(mclass(A, B))
for A, B in sorted(classes):
    rel = any(R.test_sigma(rows, list(A)+list(B))[0] for rows in R.matchings(A, B))
    sa, sb = signature(p, A), signature(p, B)
    np_a = sum(e for (_, _, e, _, _) in sa)
    print(f"p={p} {'RELEVABLE    ' if rel else 'NON RELEVABLE'} A={A} B={B}\n      (a) = {fmt(sa)}\n      (b) = {fmt(sb)}")
