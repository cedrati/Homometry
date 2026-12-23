#!/usr/bin/env python3
"""[Calc] Les paires homométriques non triviales de Z/p s'expliquent-elles par la construction de type
Rosenblatt–Seymour « ensembliste » : A = U ⊕ V (sommes toutes distinctes), B = U ⊕ (−V) ?
(Cette construction donne toujours Δ(A) = Δ(B) : 1_A*1_{−A} = 1_U*1_V*1_{−U}*1_{−V}.)
Claude, 17/12/2026. usage : python3 homometrie_RS.py p k"""
import itertools, sys
from collections import defaultdict
p, k = int(sys.argv[1]), int(sys.argv[2])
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
fib = defaultdict(set)
for A in itertools.combinations(range(p), k):
    if 0 in A: fib[delta(A)].add(canon(A))
pairs_RS = set()
for u in range(2, k):
    if k % u: continue
    v = k // u
    for U in itertools.combinations(range(p), u):
        if U[0] != 0: continue
        for V in itertools.combinations(range(p), v):
            if V[0] != 0: continue
            S = [(a+b) % p for a in U for b in V]
            if len(set(S)) != k: continue
            S2 = [(a-b) % p for a in U for b in V]
            if len(set(S2)) != k: continue
            cA, cB = canon(S), canon(S2)
            if cA != cB: pairs_RS.add(frozenset((cA, cB)))
nontriv = [frozenset(v) for v in fib.values() if len(v) == 2]
expl = sum(1 for f in nontriv if f in pairs_RS)
big = sum(1 for v in fib.values() if len(v) > 2)
print(f"p={p} k={k} : fibres à 2 orbites={len(nontriv)} (fibres à >2 orbites={big}) ; expliquées par A=U⊕V, B=U⊕(−V) : {expl}")
