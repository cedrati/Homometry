#!/usr/bin/env python3
"""[Calc] Contrôle du lemme S (Claude, 17/12/2026) : pour p > k², tout vecteur entier c ∈ Z^p (à translation près) tel que
Σ_{i<j} (c_i − c_j)² = k(p − k) est ±(indicatrice d'une partie de cardinal k), à translation près.
On énumère les vecteurs dont la valeur majoritaire est 0, avec au plus R coordonnées non nulles de valeur absolue ≤ M.
usage : python3 lemme_S.py p k R M"""
import itertools, sys
p, k, R, M = map(int, sys.argv[1:5])
target = k*(p-k); vals = [v for v in range(-M, M+1) if v]
found = bad = 0
for r in range(1, R+1):
    for pos in itertools.combinations(range(p), r):
        for vs in itertools.product(vals, repeat=r):
            V = sum(v*v for v in vs); S = sum(vs)
            if p*V - S*S == target:          # Lagrange : Σ_{i<j}(c_i − c_j)² = pΣc² − (Σc)²
                found += 1
                c = [0]*p
                for i, v in zip(pos, vs): c[i] = v
                vals_ = sorted(set(c))
                ok = len(vals_) == 2 and vals_[1] - vals_[0] == 1 and sorted(c.count(x) for x in vals_) == sorted([k, p-k])
                if not ok: bad += 1
print(f"p={p} k={k} (p > k² : {p > k*k}) ; vecteurs avec ≤ {R} non nuls dans [−{M},{M}] : {found} solutions, dont {bad} qui ne sont pas des ±indicatrices de cardinal k (à translation près)")
