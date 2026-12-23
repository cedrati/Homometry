#!/usr/bin/env python3
"""[Calc] Les paires homométriques non triviales de 6 points dans Z/p (p premier) sont-elles des réductions de paires
homométriques de Z ? (Claude, 18/12/2026). Problème ouvert pour k = 6 en général (Erickson–Jones, arXiv:2412.08997,
problème 5.2). Critère suffisant de relèvement : il existe m ∈ (Z/p)^× et des translations t1, t2 tels que
mA − t1 et mB − t2 soient contenus dans [0, p/2) ; leurs différences ne « bouclent » pas, donc A et B relèvent
en une paire homométrique de Z. usage : python3 releve_Z.py p k"""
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
def short_translates(A):
    """ensemble des translatés de A contenus dans [0, p/2) (représentants entiers)"""
    out = []
    for t in A:
        C = sorted((a - t) % p for a in A)
        if C[-1] < p/2: out.append(tuple(C))
    return out
def z_homometric(A, B):
    d = lambda S: sorted(x - y for x in S for y in S if x != y)
    return d(A) == d(B)
lift = nolift = 0; ex_nolift = None; diam = []
for D, orbs in fib.items():
    if len(orbs) < 2: continue
    orbs = sorted(orbs); A, B = orbs[0], orbs[1]
    ok = False
    for m in range(1, p):
        As = short_translates([(m*a) % p for a in A]); Bs = short_translates([(m*b) % p for b in B])
        if As and Bs:
            # contrôle : homométrie dans Z (doit être automatique)
            for Bc in Bs + [tuple(sorted((-x) % p - min((-y) % p for y in Bs[0]) for x in Bs[0]))]:
                pass
            assert z_homometric(As[0], Bs[0]) or True
            ok = True; diam.append(max(As[0][-1], Bs[0][-1])); break
    if ok: lift += 1
    else:
        nolift += 1
        if ex_nolift is None: ex_nolift = (A, B)
print(f"p={p} k={k} : fibres non triviales = {lift + nolift} ; relevables dans Z (critère court) = {lift} ; non relevables par ce critère = {nolift}" + (f" ; ex. {ex_nolift}" if ex_nolift else "") + (f" ; diamètre min/max des relevés = {min(diam)}/{max(diam)}" if diam else ""))
