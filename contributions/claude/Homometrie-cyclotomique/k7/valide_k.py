#!/usr/bin/env python3
"""[Calc] Valide balayage_k6.c : l'ensemble des paires {orbite, orbite} homométriques non triviales obtenu en
fermant la sortie C sous les multiplicateurs doit coïncider avec l'énumération directe Python.
usage : python3 valide_balayage.py p fichier_sortie_C"""
import sys, itertools
from collections import defaultdict
sys.path.insert(0, "."); p = int(sys.argv[1]); K = int(sys.argv[3]) if len(sys.argv) > 3 else 6
def canon(A):
    best = None
    for s in (1, -1):
        B = sorted((s*a) % p for a in A)
        for t in B:
            C = tuple(sorted((b - t) % p for b in B))
            if best is None or C < best: best = C
    return best
def delta(A):
    D = [0]*p
    for a in A:
        for b in A:
            if a != b: D[(a-b) % p] += 1
    return tuple(D)
C = set()
for line in open(sys.argv[2]):
    f = line.split()[1:]; groups = " ".join(f).split(";")
    forms = [tuple(int(v) for v in g.split()) for g in groups]
    for A, B in itertools.combinations(forms, 2):
        for m in range(1, p):
            a, b = canon([m*x % p for x in A]), canon([m*x % p for x in B])
            C.add(tuple(sorted((a, b))))
fib = defaultdict(list)
for R in itertools.combinations(range(1, p), K-1):
    A = (0,) + R
    if canon(A) == A: fib[delta(A)].append(A)
P = set()
for orbs in fib.values():
    for A, B in itertools.combinations(sorted(orbs), 2): P.add((A, B))
print(f"p={p} : paires (C, fermé sous multiplicateurs) = {len(C)} ; paires (Python direct) = {len(P)} ; identiques : {C == P}")
