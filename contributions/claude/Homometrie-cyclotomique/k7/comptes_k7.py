#!/usr/bin/env python3
"""[Calc] Nombre de paires (G-orbites non ordonnées) homométriques non triviales de 7 points dans Z/p,
à partir des sorties du balayage (fermeture par multiplicateurs). Comparaison à (p-1)(p-3)/4.
usage : python3 comptes_k7.py p1 p2 ..."""
import sys, itertools
def canon(A, p):
    best = None
    for s in (1, -1):
        B = sorted((s*a) % p for a in A)
        for t in B:
            C = tuple(sorted((b - t) % p for b in B))
            if best is None or C < best: best = C
    return best
for p in map(int, sys.argv[1:]):
    S = set()
    for line in open(f"sorties7/b7_{p}.txt"):
        forms = [tuple(int(v) for v in s.split()) for s in " ".join(line.split()[1:]).split(";")]
        for A, B in itertools.combinations(forms, 2):
            for m in range(1, p):
                S.add(tuple(sorted((canon([m*x % p for x in A], p), canon([m*x % p for x in B], p)))))
    print(f"p={p} : paires = {len(S)} ; (p-1)(p-3)/4 = {(p-1)*(p-3)//4} ; écart = {len(S) - (p-1)*(p-3)//4}")
