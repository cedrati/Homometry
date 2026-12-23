#!/usr/bin/env python3
"""[Calc] « Jumeaux homométriques » à grande échelle et batterie de métriques NON APPARIÉES.
Construction (lemme élémentaire, vérifié numériquement) : si Δ(A) = Δ(B) dans R et C est un nuage générique de R^d,
alors X = C ⊕ A·v et Y = C ⊕ B·v (sommes de Minkowski) ont le même multiensemble de vecteurs différences,
Δ(X) = Δ(C) + Δ(A)v, donc la même distribution de distances, la même covariance, etc.
On mesure quelles métriques non appariées restent aveugles (X vs Y) et lesquelles détectent, en calibrant contre :
 - témoin nul : X vs copie isométrique permutée de X (doit donner ~0) ;
 - témoin positif : X vs X' (même construction avec A remplacé par un ensemble NON homométrique de même diamètre).
Claude, 19/12/2026."""
import itertools, numpy as np, ot
from scipy.stats import wasserstein_distance
from scipy.sparse.csgraph import minimum_spanning_tree
from scipy.spatial.distance import pdist, squareform
rng = np.random.default_rng(1)
d, n = 64, 50
centres = rng.normal(size=(5, d)) * 4
C = np.vstack([centres[i % 5] + rng.normal(size=d) for i in range(n)])     # nuage « réaliste » : 5 amas
v = rng.normal(size=d); v /= np.linalg.norm(v); v *= 0.6
A = np.array([0, 1, 4, 10, 12, 17]); B = np.array([0, 1, 8, 11, 13, 17]); Cn = np.array([0, 2, 3, 9, 14, 17])  # Cn : non homométrique
mk = lambda S: np.vstack([c + s*v for c in C for s in S])
X, Y, Z = mk(A), mk(B), mk(Cn)
Q, _ = np.linalg.qr(rng.normal(size=(d, d))); Xiso = (X @ Q.T + 3.0)[rng.permutation(len(X))]
def tri_stats(P, m=200000, seed=0):
    r = np.random.default_rng(seed); I = r.integers(0, len(P), size=(m, 3)); I = I[(I[:,0]!=I[:,1])&(I[:,1]!=I[:,2])&(I[:,0]!=I[:,2])]
    a = np.linalg.norm(P[I[:,0]]-P[I[:,1]], axis=1); b = np.linalg.norm(P[I[:,1]]-P[I[:,2]], axis=1); c = np.linalg.norm(P[I[:,0]]-P[I[:,2]], axis=1)
    s = np.sort(np.c_[a, b, c], axis=1)
    return (s[:,0]**2 + s[:,1]**2 - s[:,2]**2) / (2*s[:,0]*s[:,1] + 1e-12)   # cos du plus grand angle
def metriques(P, R):
    DP, DR = pdist(P), pdist(R); MP, MR = squareform(DP), squareform(DR)
    out = {}
    out["O2 distances (W1)"] = wasserstein_distance(DP, DR)
    out["O2 covariance (écart spectral)"] = np.abs(np.sort(np.linalg.eigvalsh(np.cov(P.T))) - np.sort(np.linalg.eigvalsh(np.cov(R.T)))).max()
    s = np.median(DP)
    kP, kR = np.exp(-MP**2/(2*s*s)), np.exp(-MR**2/(2*s*s))
    out["noyau RBF (écart spectral)"] = np.abs(np.sort(np.linalg.eigvalsh(kP)) - np.sort(np.linalg.eigvalsh(kR))).max()
    out["matrice des distances (écart spectral)"] = np.abs(np.sort(np.linalg.eigvalsh(MP)) - np.sort(np.linalg.eigvalsh(MR))).max()
    out["H0 persistance / arbre couvrant (W1)"] = wasserstein_distance(minimum_spanning_tree(MP).data, minimum_spanning_tree(MR).data)
    k = 10
    kd = lambda M: np.sort(M, axis=1)[:, 1:k+1].ravel()
    out["distances aux 10-PPV (W1)"] = wasserstein_distance(kd(MP), kd(MR))
    deg = lambda M: np.bincount(np.argsort(M, axis=1)[:, 1:k+1].ravel(), minlength=len(M))
    out["degrés entrants du graphe 10-PPV (W1)"] = wasserstein_distance(deg(MP), deg(MR))
    out["O3 triangles : cos du plus grand angle (W1)"] = wasserstein_distance(tri_stats(P, seed=1), tri_stats(R, seed=2))
    u = np.ones(len(P))/len(P)
    out["Gromov-Wasserstein (approx., ×1e3)"] = 1e3*ot.gromov.gromov_wasserstein2(MP/MP.max(), MR/MP.max(), u, u, loss_fun='square_loss')
    return out
print(f"nuages : {len(X)} points dans R^{d} ; contrôle Δ : distributions des distances X/Y identiques à {np.abs(np.sort(pdist(X))-np.sort(pdist(Y))).max():.1e} près")
M0, M1, M2 = metriques(X, Xiso), metriques(X, Y), metriques(X, Z)
print(f"{'métrique non appariée':45s} {'nul (X~X iso)':>14s} {'JUMEAUX X/Y':>14s} {'positif X/Z':>14s}  verdict")
for key in M0:
    a, b, c = M0[key], M1[key], M2[key]
    seuil = max(10*a, 1e-9, 0.05*c)
    print(f"{key:45s} {a:14.3e} {b:14.3e} {c:14.3e}  {'DÉTECTE' if b > seuil else 'aveugle'}")
