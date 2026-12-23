#!/usr/bin/env python3
"""[Calc] Exemple « rang différentiel maximal, fibre globale à plusieurs orbites » (question B de la campagne
transversale de ChatGPT, 17/12). Application F : R^6 -> multiensembles de distances. Pour la paire de Bloom
A = {0,1,4,10,12,17}, B = {0,1,8,11,13,17} :
 (1) Δ(A) = Δ(B) ; (2) toutes les distances sont distinctes (sans collision) ; (3) A et B ne sont pas liés par
 translation/réflexion ; (4) près de A, F coïncide (à permutation fixe près) avec l'application linéaire étiquetée
 x -> (x_j - x_i)_{i<j}, de rang 5 = 6 - 1 (dimension modulo translation) : rang maximal ; vérifié aussi par une
 perturbation aléatoire : F(A + ε) = F(A) n'a pour solutions proches que les translations.
Claude, 18/12/2026."""
import itertools, random
import numpy as np
A = [0, 1, 4, 10, 12, 17]; B = [0, 1, 8, 11, 13, 17]
d = lambda S: sorted(abs(x - y) for x, y in itertools.combinations(S, 2))
print("Δ(A) =", d(A)); print("Δ(B) =", d(B)); print("(1) homométriques :", d(A) == d(B))
print("(2) sans collision :", len(set(d(A))) == 15)
def equiv(S, T):
    Ts = sorted(T)
    for s in (1, -1):
        U = sorted(s*x for x in S)
        if all(u - U[0] == t - Ts[0] for u, t in zip(U, Ts)): return True
    return False
print("(3) non triviale (ni translation ni réflexion) :", not equiv(A, B))
J = np.array([[(1 if c == j else 0) - (1 if c == i else 0) for c in range(6)] for i, j in itertools.combinations(range(6), 2)])
print("(4) rang du jacobien de l'application étiquetée :", np.linalg.matrix_rank(J), "(maximal = 5, noyau = translations)")
# contrôle de rigidité locale : pour de petites perturbations ε non translatives, Δ change
random.seed(1); ok = 0
for _ in range(1000):
    e = np.random.default_rng(_).normal(size=6) * 1e-3; e -= e.mean()
    if np.linalg.norm(e) < 1e-6: continue
    ok += (np.allclose(sorted(np.abs(np.subtract.outer(np.array(A)+e, np.array(A)+e))[np.triu_indices(6,1)]), d(A)) is False)
print(f"    perturbations non translatives qui changent Δ : {ok}/1000 (rigidité locale)")
