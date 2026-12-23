#!/usr/bin/env python3
"""Contrôle indépendant k=6 : énumération directe des paires homométriques de Z de diamètre <= D, comparées aux
membres des familles du moteur (classe_feuilles.py)."""
import sys, itertools
from collections import defaultdict
from math import gcd
D = int(sys.argv[1]); K = 6
def canon_set(S): return min(tuple(sorted(s*x - min(s*y for y in S) for x in S)) for s in (1, -1))
groups = defaultdict(set)
for d in range(K-1, D+1):
    for mid in itertools.combinations(range(1, d), K-2):
        S = (0,) + mid + (d,)
        if canon_set(S) != S: continue
        groups[tuple(sorted(b-a for a, b in itertools.combinations(S, 2)))].add(S)
fib = [sorted(g) for g in groups.values() if len(g) >= 2]
print(f"D <= {D} : fibres non triviales = {len(fib)} ; tailles {sorted(set(len(f) for f in fib))}")
for f in fib: print(" ", " / ".join(" ".join(map(str, S)) for S in f))
