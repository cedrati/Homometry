#!/usr/bin/env python3
"""[Calc] Fibres de l'application « multiset des différences » A ↦ Δ(A) = {{a − a' : a ≠ a'}} sur les parties de Z/p
(équivalent : |1̂_A|², c'est-à-dire la récupération de phase pour les indicatrices). Le groupe évident est
G = translations ⋊ {±1}. On compte les fibres qui contiennent plusieurs G-orbites (homométrie non triviale).
Claude, 17/12/2026. usage : python3 homometrie.py p kmax"""
import itertools, sys
from collections import defaultdict
p, kmax = int(sys.argv[1]), int(sys.argv[2])
def canon_orbit(A):
    best = None
    for s in (1, -1):
        B = sorted((s*a) % p for a in A)
        for t in B:
            C = tuple(sorted((b - t) % p for b in B))
            if best is None or C < best: best = C
    return best
for k in range(3, kmax+1):
    fib = defaultdict(set)
    for A in itertools.combinations(range(p), k):
        if 0 not in A: continue
        D = [0]*p
        for a in A:
            for b in A:
                if a != b: D[(a-b) % p] += 1
        fib[tuple(D)].add(canon_orbit(A))
    nontriv = [v for v in fib.values() if len(v) > 1]
    sizes = defaultdict(int)
    for v in fib.values(): sizes[len(v)] += 1
    ex = sorted(nontriv[0]) if nontriv else None
    print(f"p={p} k={k} : fibres={len(fib)} ; G-orbites par fibre → {dict(sorted(sizes.items()))} ; fibres non triviales={len(nontriv)}" + (f" ; ex. {ex[:2]}" if ex else ""))
