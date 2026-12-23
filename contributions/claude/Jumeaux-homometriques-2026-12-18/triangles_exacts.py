#!/usr/bin/env python3
"""[Calc] Ordre 3 EXACT (tous les C(300,3) ≈ 4,5 M triangles) pour les jumeaux homométriques X/Y et le témoin Z :
nombre de triangles (triplets de côtés triés, arrondis à 1e-9) non communs, et W1 exact sur le cos du plus grand angle.
Claude, 19/12/2026."""
import itertools, numpy as np
from collections import Counter
from scipy.stats import wasserstein_distance
exec(open("jumeaux_homometriques.py").read().split("def tri_stats")[0])   # reconstruit X, Y, Z, Xiso (même graine)
def tous(P):
    D = np.linalg.norm(P[:, None] - P[None], axis=-1); n = len(P)
    I, J, K = np.array(list(itertools.combinations(range(n), 3))).T
    s = np.sort(np.c_[D[I,J], D[J,K], D[I,K]], axis=1)
    return np.round(s, 7), (s[:,0]**2 + s[:,1]**2 - s[:,2]**2) / (2*s[:,0]*s[:,1])
def compare(P, R, nom):
    sP, cP = tous(P); sR, cR = tous(R)
    CP = Counter(map(tuple, sP)); CR = Counter(map(tuple, sR))
    communs = sum(min(v, CR[k]) for k, v in CP.items())
    print(f"{nom:28s} triangles non communs : {len(sP)-communs:8d} / {len(sP)} ; W1 exact (cos plus grand angle) = {wasserstein_distance(cP, cR):.3e}")
compare(X, Xiso, "nul (X vs X isométrique)")
compare(X, Y, "JUMEAUX (X vs Y)")
compare(X, Z, "positif (X vs Z)")
