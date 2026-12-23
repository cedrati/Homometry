#!/usr/bin/env python3
"""[Calc] Contrôle du lemme de suppression (§1, lemme 6') : pour r lignes indépendantes R d'une matrice d'appariement,
et pour TOUT choix d'une colonne s côté A et d'une colonne t côté B, la sous-matrice M_R privée de s et t garde le
rang r ; et le mineur non nul obtenu vérifie |det| <= produit des normes tronquées <= B_k(r).
Claude, 18/12/2026. usage : python3 verif_lemme_suppression.py k n graine"""
import sys, random, itertools, math
import cypari2; pari = cypari2.Pari()
k, n, seed = map(int, sys.argv[1:4]); random.seed(seed)
PAIRS = list(itertools.combinations(range(k), 2)); E = len(PAIRS)
bad = 0; maxratio = 0; tests = 0
for _ in range(n):
    perm = random.sample(range(E), E); rows = []
    for e, f in enumerate(perm):
        (i, j), (i2, j2) = PAIRS[e], PAIRS[f]; eps = random.choice((1, -1))
        r = [0]*(2*k); r[i] += 1; r[j] -= 1; r[k+i2] -= eps; r[k+j2] += eps; rows.append(r)
    M = pari.matrix(E, 2*k, [v for r in rows for v in r]); rq = int(pari.matrank(M))
    # r lignes indépendantes : on prend la première base de lignes trouvée par ordre aléatoire
    order = random.sample(range(E), E); R = []
    for e in order:
        cand = R + [e]
        if int(pari.matrank(pari.matrix(len(cand), 2*k, [v for c in cand for v in rows[c]]))) == len(cand): R = cand
    assert len(R) == rq
    for s in range(k):
        for t in range(k, 2*k):
            cols = [c for c in range(2*k) if c not in (s, t)]
            Ms = pari.matrix(rq, len(cols), [rows[e][c] for e in R for c in cols])
            tests += 1
            if int(pari.matrank(Ms)) != rq: bad += 1; continue
            # un mineur non nul : colonnes d'une base (matindexrank)
            idx = pari.matindexrank(Ms)[1]
            sub = pari.matrix(rq, rq, [rows[e][cols[int(c)-1]] for e in R for c in idx])
            d = abs(int(pari.matdet(sub)))
            had = math.prod(math.sqrt(sum(rows[e][c]**2 for c in cols)) for e in R)
            maxratio = max(maxratio, d/had)
print(f"k={k} : {tests} suppressions (s, t) testées ; rang perdu : {bad} ; max |det|/Hadamard tronqué = {maxratio:.3f} (doit être <= 1)")
