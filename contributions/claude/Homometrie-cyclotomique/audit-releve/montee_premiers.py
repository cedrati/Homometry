#!/usr/bin/env python3
"""[Calc] Recherche locale (montée aléatoire) d'appariements signés de 6 points dont le dernier facteur invariant
d_r a un GRAND facteur premier : explore l'ensemble « algébrique » des premiers de chute de rang (appariements non
nécessairement réalisables par des ensembles). Donne des minorants (exemples), jamais l'ensemble exact.
Claude, 18/12/2026. usage : python3 montee_premiers.py k essais pas graine"""
import sys, random, itertools
import cypari2; pari = cypari2.Pari()
k, essais, pas, seed = map(int, sys.argv[1:5]); random.seed(seed)
PAIRS = list(itertools.combinations(range(k), 2)); E = len(PAIRS)
def M_of(perm, sg):
    rows = []
    for e in range(E):
        (i, j), (i2, j2) = PAIRS[e], PAIRS[perm[e]]
        r = [0]*(2*k); r[i] += 1; r[j] -= 1; r[k+i2] -= sg[e]; r[k+j2] += sg[e]; rows.append(r)
    return pari.matrix(E, 2*k, [v for r in rows for v in r])
def score(perm, sg):
    nz = [abs(int(x)) for x in pari.matsnf(M_of(perm, sg)) if int(x)]
    dr = max(nz); r = len(nz)
    return (int(list(pari.factor(dr)[0])[-1]) if dr > 1 else 1), dr, r
trouves = {}
for _ in range(essais):
    perm = random.sample(range(E), E); sg = [random.choice((1, -1)) for _ in range(E)]
    best = score(perm, sg)
    for _ in range(pas):
        p2, s2 = perm[:], sg[:]
        if random.random() < 0.5:
            a, b = random.sample(range(E), 2); p2[a], p2[b] = p2[b], p2[a]
        else:
            s2[random.randrange(E)] *= -1
        sc = score(p2, s2)
        if sc[0] >= best[0]: perm, sg, best = p2, s2, sc
    q, dr, r = best
    if q > 1 and q not in trouves: trouves[q] = (dr, r, perm[:], sg[:])
print(f"k={k} : premiers de chute de rang atteints par montée ({essais} essais × {pas} pas) :", sorted(trouves))
for q in sorted(trouves)[-3:]:
    dr, r, perm, sg = trouves[q]; print(f"   p={q} : d_r={dr}, rang_Q={r}, appariement={perm}, signes={sg}")
