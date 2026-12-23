#!/usr/bin/env python3
"""[Calc] Structure de la paramétrisation F1 modulo p : valeurs de c exclues (collisions / trivialité) pour u = 1,
taille des fibres de Φ:(u,c) -> {[A],[B]}, et forme explicite des paramètres équivalents à (1,c)."""
import sys
from collections import Counter, defaultdict
def canon(A, p):
    best = None
    for s in (1, -1):
        B = sorted((s*a) % p for a in A)
        for t in B:
            C = tuple(sorted((b - t) % p for b in B))
            if best is None or C < best: best = C
    return best
X, Y, X2, Y2 = (0,1,3,6), (0,1,5), (0,3,5,6), (0,4,5)
def phi(u, c, p):
    A = {(u*x) % p for x in X} | {(c + u*y) % p for y in Y}
    B = {(u*x) % p for x in X2} | {(c + u*y) % p for y in Y2}
    if len(A) != 7: return "collision A"
    if len(B) != 7: return "collision B"
    a, b = canon(A, p), canon(B, p)
    if a == b: return "triviale"
    return tuple(sorted((a, b)))
for p in map(int, sys.argv[1:]):
    exclus = defaultdict(list)
    for c in range(p):
        r = phi(1, c, p)
        if isinstance(r, str): exclus[r].append(c if c <= p//2 else c - p)
    fib = defaultdict(list)
    for u in range(1, p):
        for c in range(p):
            r = phi(u, c, p)
            if not isinstance(r, str): fib[r].append((u, c))
    tailles = Counter(len(v) for v in fib.values())
    print(f"p={p} : exclus pour u=1 : {dict(exclus)} ; tailles des fibres : {dict(tailles)}")
    # paramètres équivalents à (1, c0) pour un c0 générique
    c0 = 20
    eq = fib[phi(1, c0, p)]
    print(f"   paramètres équivalents à (1,{c0}) : {[(u, c, (c - c0*u) % p) for u, c in eq]}")
