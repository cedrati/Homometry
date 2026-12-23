#!/usr/bin/env python3
"""[Calc] Recherche CIBLÉE (non exhaustive) de paires homométriques de k points dans Z/p dont A et B sont stables
par un multiplicateur ω d'ordre m (autour d'un centre), comme les classes non relevables observées
(k=6, p=31 ; k=7, p=19, 31, 43). Ensembles = réunions d'orbites {0} et a<ω> (|a<ω>| = m), de cardinal k.
Coût O(p^2) par premier : couvre tout l'intervalle 131 <= p <= 431 laissé ouvert par le balayage brut.
Pour chaque paire trouvée : test exact de relèvement (tous les appariements). Claude, 19/12/2026.
usage : python3 recherche_symetrique.py k pmin pmax"""
import sys, itertools
from collections import defaultdict
k, pmin, pmax = map(int, sys.argv[1:4])
def isprime(n): return n > 1 and all(n % d for d in range(2, int(n**.5)+1))
def canon(A, p):
    best = None
    for s in (1, -1):
        B = sorted((s*a) % p for a in A)
        for t in B:
            C = tuple(sorted((b - t) % p for b in B))
            if best is None or C < best: best = C
    return best
def key(A, p): return tuple(sorted(min((a-b) % p, (b-a) % p) for a, b in itertools.combinations(A, 2)))
def decomps(k, m):
    """nombre d'orbites de taille m et présence du centre"""
    out = []
    for c in (0, 1):
        if (k - c) % m == 0 and (k - c)//m >= 1: out.append((c, (k - c)//m))
    return out
resultats = []
for p in range(pmin, pmax+1):
    if not isprime(p): continue
    for m in range(3, k+1):
        if (p - 1) % m: continue
        g = next(x for x in range(2, p) if all(pow(x, (p-1)//q, p) != 1 for q in {q for q in range(2, p) if (p-1) % q == 0 and isprime(q)}))
        w = pow(g, (p-1)//m, p); H = sorted({pow(w, i, p) for i in range(m)})
        reps = sorted({min(a*h % p for h in H) for a in range(1, p)})          # représentants des classes a<ω>
        for c, r in decomps(k, m):
            fib = defaultdict(set)
            for combo in itertools.combinations(reps, r):
                A = ([0] if c else []) + [a*h % p for a in combo for h in H]
                if len(set(A)) != k: continue
                fib[key(A, p)].add(canon(A, p))
            for K_, orbs in fib.items():
                if len(orbs) >= 2:
                    for A, B in itertools.combinations(sorted(orbs), 2): resultats.append((p, m, c, A, B))
print(f"k={k}, {pmin}<=p<={pmax} : paires symétriques trouvées (avant test de relèvement) = {len(resultats)}")
sys.argv = [sys.argv[0], "3", str(k)]
import releve_exact as R
vus = set()
for p, m, c, A, B in resultats:
    R.p = p; R.H = (p-1)//2
    # classe modulo multiplicateurs
    cl = min(tuple(sorted((canon([u*x % p for x in A], p), canon([u*x % p for x in B], p)))) for u in range(1, p))
    if (p, cl) in vus: continue
    vus.add((p, cl))
    rel = R.lift_hist(A, B) or any(R.test_sigma(rows, list(A)+list(B))[0] for rows in R.matchings(A, B))
    print(f"  p={p} (p mod 3 = {p % 3}) ordre m={m} centre={c} : {A} / {B} -> {'relevable' if rel else 'NON RELEVABLE'}")
