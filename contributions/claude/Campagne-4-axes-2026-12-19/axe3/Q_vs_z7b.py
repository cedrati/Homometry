#!/usr/bin/env python3
"""Contrôle inconditionnel : pour tout (u,c) premiers entre eux avec Q(u,c) à 7 points et diam Q <= 112,
Q(u,c) n'appartient à aucune paire homométrique non triviale de la liste EXHAUSTIVE z7b (diamètre <= 112, PR #21).
Avec la Proposition de Ljunggren [D], cela prouve : partie non réciproque de S(x^u,x^c) irréductible pour diam <= 112."""
import math, sys
def canon(S): return tuple(min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1)))
homo = set()
for line in open(sys.argv[1]):
    for s in line.strip().split(";"):
        if s.strip(): homo.add(canon(tuple(map(int, s.split()))))
n = 0; hits = []
for u in range(1, 113):
    for c in range(-112, 113):
        if math.gcd(u, abs(c)) != 1: continue
        Q = [0, u, 2*u, 3*u, c, c+u, c+2*u]
        if len(set(Q)) < 7 or max(Q) - min(Q) > 112: continue
        n += 1
        if canon(Q) in homo: hits.append((u, c))
print(f"Q(u,c) à 7 points, pgcd = 1, diam <= 112 : {n} couples ; présents dans une paire homométrique : {len(hits)} {hits[:10]}")
