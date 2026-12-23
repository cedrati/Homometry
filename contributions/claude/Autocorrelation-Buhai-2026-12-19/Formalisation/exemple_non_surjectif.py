#!/usr/bin/env python3
"""Exemple explicite d'injection Θ strictement non surjective [Calc exact, moteur rationnel pur].
Instance F1(u,c) = (2,29) : P_A = T(x^2) · S' · Φ7, avec le choix F = T(x^2)·Φ7 (Φ7 déplacé du côté de T).
On calcule : base de E(F,G), noyau de Θ, Im Θ, Im Θ + <1_A,1_B>, le noyau d'appariement maximal K (dim 4),
le quotient K / (Im Θ + <1_A,1_B>) et un représentant de la direction perdue, exprimé dans la base (1_A,1_B,U,C)
de la famille F1 (U = d/du, C = d/dc des positions)."""
import json
from fractions import Fraction as Fr
exec(open("noyau_theta.py").read().split('if __name__ == "__main__":')[0])
r = next(x for x in json.load(open("sortie_campagne.json")) if x["nom"] == "(u,c)=(2,29)")
A = sorted(r["A"]); B0 = sorted(r["B_attendu"]); k = 7
PA = Pol({a: 1 for a in A})
facs = [parse(f) for f, e, _, _ in r["facteurs"]]
T2 = next(f for f in facs if f.deg() == 6 and not is_recip(f) and divmod_exact(PA, f) is not None)
Phi7 = next(f for f in facs if is_recip(f))
F = T2 * Phi7; G = divmod_exact(PA, F); assert G is not None
e = etude(F, G)
print("dim E =", e["dimE"], "; dim ker Θ =", e["dimKer"], "; dim Im Θ =", e["dimIm"])
pa, pb = e["ptsA"], e["ptsB"]; Bref = [v - pb[0] for v in pb]; Bc = [v - B0[0] for v in B0]
img = e["img"]
if Bref != Bc: img = [row[:k] + [-v for v in reversed(row[k:])] for row in img]
one = [Fr(1)]*k + [Fr(0)]*k; oneB = [Fr(0)]*k + [Fr(1)]*k
Imt = img + [one, oneB]; print("dim(Im Θ + <1_A,1_B>) =", rank(Imt, 2*k), "-> d_fact =", rank(Imt, 2*k) - 2)
# famille F1 en étiquettes croissantes : positions A = (0,u,3u,6u,c,c+u,c+5u) triées pour (2,29)
u, c = 2, 29
formesA = sorted([(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)], key=lambda f: f[0]*u + f[1]*c)
formesB = sorted([(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)], key=lambda f: f[0]*u + f[1]*c)
Uv = [Fr(f[0]) for f in formesA] + [Fr(f[0]) for f in formesB]; Cv = [Fr(f[1]) for f in formesA] + [Fr(f[1]) for f in formesB]
K = [one, oneB, Uv, Cv]
print("famille F1 (1_A,1_B,U,C) : dim =", rank(K, 2*k), "; contient Im Θ :", all(in_span(v, K, 2*k) for v in img))
# coordonnées de Im Θ dans la base K
for v in img:
    for a in range(-60, 61):
        pass
# résolution : v = α1_A + β1_B + γU + δC
def coords(v):
    M = [[K[j][i] for j in range(4)] + [v[i]] for i in range(2*k)]
    R, piv = rref(M, 5); sol = [Fr(0)]*4
    for row, p in zip(R, piv):
        if p < 4: sol[p] = row[4]
    return sol
print("Im Θ en coordonnées (1_A,1_B,U,C) :")
for v in img: print("   ", [str(x) for x in coords(v)])
print("=> Im Θ + translations = <1_A, 1_B, u·U + c·C> (dilatation seule) ? ",
      in_span([u*a + c*b for a, b in zip(Uv, Cv)], Imt, 2*k), "; U ∈ ? ", in_span(Uv, Imt, 2*k), "; C ∈ ? ", in_span(Cv, Imt, 2*k))
print("direction perdue (représentant du quotient de dim", rank(K, 2*k) - rank(Imt, 2*k), ") : C (variation du rapport c/u à u fixé)")
