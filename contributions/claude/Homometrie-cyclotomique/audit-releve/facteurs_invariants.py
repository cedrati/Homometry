#!/usr/bin/env python3
"""[Calc] Facteurs invariants des matrices d'appariement de k points (k = 5, 6) pour des appariements signés
ALÉATOIRES (sans réalisabilité). Pour chaque échantillon : rang r, produit Δ_r = d_1⋯d_r (pgcd des mineurs r×r),
premiers divisant d_r (= premiers de chute de rang). Contrôle de la borne affinée B_k(r) du §4.
C'est un échantillonnage : il ne prouve rien sur l'ensemble exact des premiers exceptionnels.
Claude, 18/12/2026. usage : python3 facteurs_invariants.py k n graine"""
import sys, random, itertools, math
from collections import Counter
import cypari2; pari = cypari2.Pari()
k, n, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); random.seed(seed)
PAIRS = list(itertools.combinations(range(k), 2)); E = len(PAIRS)
def borne(r):
    d = -(-2*r // k)                      # degré max >= ceil(2r/k) dans un graphe à r arêtes sur k sommets
    best = 0
    for dA in range(d, min(r, k-1)+1):
        for dB in range(d, min(r, k-1)+1):
            for o in range(0, min(dA, dB)+1):
                if dA + dB - o > r: continue
                # le pire cas sur les recouvrements, pour les degrés imposés >= d : on maximise
                best = max(best, 2**o * 3**(dA+dB-2*o) * 4**(r-dA-dB+o))
    # on ne peut pas choisir dA, dB plus petits que d ; la borne utilise le max sur les configurations admises
    return math.isqrt(best) + (0 if math.isqrt(best)**2 == best else 1)
stats = Counter(); premiers = Counter(); viol = 0; maxD = Counter()
for _ in range(n):
    perm = random.sample(range(E), E)
    rows = []
    for e, f in enumerate(perm):
        (i, j), (i2, j2) = PAIRS[e], PAIRS[f]; eps = random.choice((1, -1))
        r = [0]*(2*k); r[i] += 1; r[j] -= 1; r[k+i2] -= eps; r[k+j2] += eps; rows.append(r)
    M = pari.matrix(E, 2*k, [v for r in rows for v in r])
    snf = [abs(int(x)) for x in pari.matsnf(M)]; nz = [x for x in snf if x]
    r = len(nz); Dr = math.prod(nz); dr = max(nz)
    stats[r] += 1; maxD[r] = max(maxD[r], Dr)
    if Dr > borne(r): viol += 1
    for q in pari.factor(dr)[0] if dr > 1 else []: premiers[int(q)] += 1
print(f"k={k}, {n} appariements aléatoires (graine {seed})")
print("  rangs :", dict(sorted(stats.items())))
print("  max Δ_r observé par rang :", dict(sorted(maxD.items())), " ; bornes B_k(r) :", {r: borne(r) for r in sorted(stats)})
print("  violations de la borne :", viol)
print("  premiers de chute de rang observés (premier : fréquence) :", dict(sorted(premiers.items())))
