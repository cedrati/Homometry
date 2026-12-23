#!/usr/bin/env python3
"""[Calc] Démonstration : des statistiques NON APPARIÉES d'ordre 2 (distribution des distances) ne distinguent pas
deux nuages non isométriques ; une statistique d'ordre 3 (distribution des triangles) les distingue.
Nuages tirés de paires homométriques : (i) paire de Bloom dans R, plongée isométriquement dans R^64 ;
(ii) paire purement cyclique de Z/19 placée sur le cercle unité (cordes).
Claude, 18/12/2026."""
import itertools, numpy as np
from scipy.stats import wasserstein_distance
rng = np.random.default_rng(0)
def nuage_droite(S, d=64):
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))          # isométrie aléatoire de R^d
    X = np.zeros((len(S), d)); X[:, 0] = S
    return X @ Q.T + rng.normal(size=d)                     # rotation + translation
def nuage_cercle(S, p):
    th = 2*np.pi*np.array(S)/p
    return np.c_[np.cos(th), np.sin(th)]
def dist(X): return np.linalg.norm(X[:, None] - X[None], axis=-1)
def o2(X):
    D = dist(X); return np.sort(D[np.triu_indices(len(X), 1)])
def o3(X):
    D = dist(X); return sorted(tuple(np.round(sorted((D[i,j], D[j,k], D[i,k])), 9)) for i, j, k in itertools.combinations(range(len(X)), 3))
def aire(X):
    D = dist(X); out = []
    for i, j, k in itertools.combinations(range(len(X)), 3):
        a, b, c = D[i,j], D[j,k], D[i,k]; s = (a+b+c)/2
        out.append(np.sqrt(max(s*(s-a)*(s-b)*(s-c), 0)))
    return np.array(out)
def congruents(X, Y):
    """test exact (petits n) : existe-t-il une bijection préservant toutes les distances ?"""
    DX, DY = dist(X), dist(Y); n = len(X)
    return any(np.allclose(DX, DY[np.ix_(pi, pi)], atol=1e-8) for pi in map(list, itertools.permutations(range(n))))
for nom, X, Y in [("Bloom dans R^64", nuage_droite([0,1,4,10,12,17]), nuage_droite([0,1,8,11,13,17])),
                  ("Z/19 sur le cercle", nuage_cercle([0,1,2,3,6,10], 19), nuage_cercle([0,1,2,4,5,11], 19))]:
    a2, b2 = o2(X), o2(Y)
    print(f"== {nom}")
    print(f"   isométriques (toutes bijections testées) : {congruents(X, Y)}")
    print(f"   ORDRE 2 : distributions des 15 distances égales : {np.allclose(a2, b2)} ; W1 = {wasserstein_distance(a2, b2):.2e}")
    tA, tB = o3(X), o3(Y)
    print(f"   ORDRE 3 : multiensembles des 20 triangles égaux : {tA == tB} ; triangles communs : {sum(min(tA.count(t), tB.count(t)) for t in set(tA))}/20")
    print(f"            W1 entre distributions des aires de triangles = {wasserstein_distance(aire(X), aire(Y)):.4f}")
