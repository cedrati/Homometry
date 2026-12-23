#!/usr/bin/env python3
"""[Calc] k = 6, p premier : classe chaque fibre homométrique non triviale en
  (a) ombre de Z (relèvement par critère élargi), (s) stabilisateur affine, (b) purement cyclique ;
et donne pour chaque type la factorisation de N(a) = Res(A(x), Φ_p) (signature arithmétique).
Claude, 18/12/2026. usage : python3 cycliques_k6.py p"""
import itertools, sys
from collections import defaultdict, Counter
import cypari2; pari = cypari2.Pari()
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
    D = bytearray(p)
    for a in A:
        for b in A:
            if a != b: D[(a-b) % p] += 1
    return bytes(D)
fib = defaultdict(list)
for R in itertools.combinations(range(1, p), k-1):
    A = (0,) + R
    if canon(A) == A: fib[delta(A)].append(A)
def translates(A): return [tuple(sorted((a - t) % p for a in A)) for t in A]
dZ = lambda S: sorted(x - y for x in S for y in S if x != y)
def lift(A, B):
    for m in range(1, p):
        mA = [(m*a) % p for a in A]; mB = [(m*b) % p for b in B]
        for TA in translates(mA):
            for TB in translates(mB) + translates([(-x) % p for x in mB]):
                if dZ(TA) == dZ(TB): return (m, TA, TB)
    return None
def stab(A):
    S = set(A)
    return [(m, t) for m in range(2, p-1) for t in range(p) if {(m*a+t) % p for a in A} == S]
def norm(A):
    return int(pari(f"abs(polresultant({'+'.join('x^%d' % a for a in A)}, polcyclo({p})))"))
types = Counter(); sig = defaultdict(Counter); ex = []
for D, orbs in fib.items():
    if len(orbs) < 2: continue
    A, B = orbs[0], orbs[1]
    if lift(A, B): t = "a"
    elif stab(A) or stab(B): t = "s"
    else: t = "b"
    types[t] += 1
    N = norm(A); f = pari.factor(N)
    primes = tuple(int(q) for q in f[0])
    sig[t][primes] += 1
    if t == "b" and len(ex) < 6: ex.append((A, B, N, primes))
print(f"p={p} (p mod 4 = {p % 4}, p mod 3 = {p % 3}) k=6 : fibres non triviales = {sum(types.values())} ;"
      f" ombres de Z = {types['a']} ; stab. affine = {types['s']} ; purement cycliques = {types['b']}")
for t in "asb":
    if sig[t]: print(f"  type {t} : premiers de N(a) (signature -> nb) : {dict(sig[t].most_common(8))}")
for e in ex: print("   cyclique :", e)
