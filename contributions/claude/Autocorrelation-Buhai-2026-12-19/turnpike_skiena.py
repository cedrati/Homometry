#!/usr/bin/env python3
"""Troisième méthode, indépendante de toute factorisation et de toute liste : retour arrière de Skiena (1990) pour le
problème du turnpike. Entrée : le multiensemble des 21 distances de A. Sortie : TOUS les ensembles X ⊂ Z (0 ∈ X,
max = diamètre) ayant ce multiensemble, puis classes à réflexion près. Exhaustif par construction : à chaque étape
la plus grande distance restante est réalisée soit depuis 0 (point y = d), soit depuis le diamètre (y = D - d)."""
import sys, json
from collections import Counter
def turnpike(dist):
    D = max(dist); rest = Counter(dist); rest[D] -= 1
    if rest[D] == 0: del rest[D]
    X = [0, D]; sols = []
    def rec(X, rest):
        if not rest: sols.append(sorted(X)); return
        d = max(rest)
        for y in {d, D - d}:
            need = Counter(abs(y - x) for x in X)
            if all(rest[k] >= v for k, v in need.items()):
                rest2 = rest - need
                rec(X + [y], rest2)
    rec(X, rest)
    return sorted({tuple(s) for s in sols})
def canon(S): return tuple(min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1)))
if __name__ == "__main__":
    res = json.load(open("sortie_campagne.json"))
    lignes = []
    for r in res:
        A = sorted(r["A"]); dist = [b - a for i, a in enumerate(A) for b in A[i+1:]]
        sols = turnpike(dist)
        cl = sorted({canon(s) for s in sols})
        fact = sorted(tuple(c) for c in r["classes"])
        lignes.append(f"{r['type']:13s} {r['nom']:15s} solutions={len(sols)} classes={len(cl)} "
                      f"identique_factorisation={'OUI' if cl == fact else 'NON'}")
    open("sortie_turnpike_skiena.txt", "w").write("\n".join(lignes) + "\n"); print("\n".join(lignes))
