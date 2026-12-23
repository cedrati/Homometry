#!/usr/bin/env python3
"""[Calc] Vérifie le principe « chute de rang » : si (A, B) est homométrique dans Z/p et que, pour un appariement
des différences, le système linéaire entier M_σ (a_i − a_j = ε(b_i' − b_j')) garde le même rang mod p que sur Q,
alors (A, B) se relève en une paire homométrique de Z. Donc une paire purement cyclique force p | facteurs
invariants de M_σ. On affiche rang_Q, rang_p et les facteurs invariants (matsnf) pour chaque fibre non triviale.
Claude, 18/12/2026. usage : python3 chute_de_rang.py p"""
import itertools, sys
from collections import defaultdict, Counter
import cypari2; pari = cypari2.Pari()
p = int(sys.argv[1]); k = int(sys.argv[2]) if len(sys.argv) > 2 else 6
def canon(A):
    best = None
    for s in (1, -1):
        B = sorted((s*a) % p for a in A)
        for t in B:
            C = tuple(sorted((b - t) % p for b in B))
            if best is None or C < best: best = C
    return best
def delta(A):
    D = bytearray(p)
    for a in A:
        for b in A:
            if a != b: D[(a-b) % p] += 1
    return bytes(D)
fib = defaultdict(list)
for R in itertools.combinations(range(1, p), k-1):
    A = (0,) + R
    if canon(A) == A: fib[delta(A)].append(A)
def matching(A, B):
    used = set(); rows = []
    for i, j in itertools.combinations(range(k), 2):
        d = (A[i] - A[j]) % p
        for i2, j2 in itertools.combinations(range(k), 2):
            if (i2, j2) in used: continue
            e = (B[i2] - B[j2]) % p
            if e == d or e == (-d) % p:
                eps = 1 if e == d else -1; used.add((i2, j2))
                r = [0]*(2*k); r[i] += 1; r[j] -= 1; r[k+i2] -= eps; r[k+j2] += eps; rows.append(r); break
        else: return None
    return rows
stats = Counter()
for D, orbs in fib.items():
    if len(orbs) < 2: continue
    A, B = orbs[0], orbs[1]
    M = matching(A, B)
    Mp = pari.matrix(len(M), 2*k, [x for r in M for x in r])
    rq = int(pari.matrank(Mp)); rp = int(pari(f"matrank({Mp}*Mod(1,{p}))"))
    snf = [int(x) for x in pari.matsnf(Mp) if int(x) != 0]
    stats[(rq, rp, tuple(sorted(set(snf))))] += 1
print(f"p={p} k={k} : (rang_Q, rang_p, facteurs invariants non nuls) -> nb de fibres : {dict(stats)}")
