#!/usr/bin/env python3
"""[Calc] Pour les fibres homométriques non triviales (k = 6) NON relevables dans Z par le critère court, on cherche :
(a) un relèvement par critère élargi : mA − t1 et mB − t2 dans [0, L) avec Z-homométrie testée directement (L < p) ;
(b) le stabilisateur affine de A et de B (x ↦ mx + t, m ≠ 1), c'est-à-dire une structure multiplicative.
Claude, 18/12/2026. usage : python3 analyse_nonrelevables.py p"""
import itertools, sys
from collections import defaultdict
p = int(sys.argv[1]); k = 6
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
def translates(A): return [tuple(sorted((a - t) % p for a in A)) for t in A]
dZ = lambda S: sorted(x - y for x in S for y in S if x != y)
def liftable_Z(A, B):
    for m in range(1, p):
        mA = [(m*a) % p for a in A]; mB = [(m*b) % p for b in B]
        for TA in translates(mA):
            for TB in translates(mB) + translates([(-x) % p for x in mB]):
                if dZ(TA) == dZ(TB): return (m, TA, TB)
    return None
def affine_stab(A):
    S = set(A); st = []
    for m in range(2, p):
        for t in range(p):
            if {(m*a + t) % p for a in A} == S: st.append((m, t))
    return st
short = lambda A, B: any(max(TA) < p/2 for TA in translates(A))
n_ext = n_stab = n_none = 0; exs = []
for D, orbs in fib.items():
    if len(orbs) < 2: continue
    A, B = sorted(orbs)[:2]
    L = liftable_Z(A, B)
    stA, stB = affine_stab(A), affine_stab(B)
    if L: n_ext += 1
    elif stA or stB: n_stab += 1; exs.append(("stab", A, stA[:2], B, stB[:2]))
    else: n_none += 1; exs.append(("rien", A, B))
print(f"p={p} k=6 : relevables dans Z (critère élargi) = {n_ext} ; non relevables mais à stabilisateur affine non trivial = {n_stab} ; ni l'un ni l'autre = {n_none}")
for e in exs[:4]: print("   ", e)
