#!/usr/bin/env python3
"""[Calc] Pour chaque fibre non triviale de Δ sur Z/p, les G-orbites qu'elle contient (G = translations ⋊ ±1)
sont-elles reliées par un multiplicateur u ∈ (Z/p)^* qui fixe Δ (uΔ = Δ) ? Si oui, la fibre s'explique par un
groupe de symétrie plus grand (stabilisateur de l'observation dans AGL(1,p)). Sinon, l'homométrie est « accidentelle ».
Claude, 17/12/2026. usage : python3 homometrie_multiplicateurs.py p kmax"""
import itertools, sys
from collections import defaultdict
p, kmax = int(sys.argv[1]), int(sys.argv[2])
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
for k in range(4, kmax+1):
    fib = defaultdict(set)
    for A in itertools.combinations(range(p), k):
        if 0 in A: fib[delta(A)].add(canon(A))
    expl = accid = 0; exA = None
    for D, orbs in fib.items():
        if len(orbs) < 2: continue
        orbs = list(orbs); ok = True
        for B in orbs[1:]:
            if not any(canon([(u*a) % p for a in orbs[0]]) == B for u in range(2, p-1)): ok = False
        if ok: expl += 1
        else:
            accid += 1
            if exA is None: exA = orbs[:2]
    print(f"p={p} k={k} : fibres non triviales expliquées par un multiplicateur={expl} ; accidentelles={accid}" + (f" ; ex. accidentel {exA}" if exA else ""))
