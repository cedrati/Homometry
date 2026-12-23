#!/usr/bin/env python3
"""Axe 1 — test adversarial du Théorème 3′ sur une AUTRE famille (k = 6, famille de Bown).
1) On prend un réseau admissible L_sigma (rang 4) produit par le moteur d'appariements (PR #23, s4_k6.txt).
2) Base K (12 x 4) ; formes de coordonnées = lignes de K ; Λ = réseau engendré par les 12 lignes (HNF) ; on exprime
   les exposants dans une base de Λ (coordonnées entières).
3) Factorisation universelle : G_U = pgcd(P_U, P_V), F_U = P_U/G_U dans Z[Λ] (sympy, multivarié, après décalage monomial).
4) Exceptions à (H) : différences d'éléments distincts (supports, valeurs de groupes de F_U·G_U et F_U^#·G_U) ->
   hyperplans de V ; on les coupe par le plan des paramètres (translations quotientées) -> rapports.
5) Aux points admissibles qui violent (H) (s'il y en a), on compare D_fact et d_app (moteur noyau_theta) :
   un écart serait un contre-exemple à la NÉCESSITÉ ou à la conclusion."""
import re, itertools, sys, json
import sympy as sp
from fractions import Fraction as Fr
from sympy.matrices.normalforms import hermite_normal_form
ns = {}; exec(open("post_familles.py").read().split("K = int(sys.argv[2])")[0], ns)
K6 = 6; fams = []; seen = set()
for line in open("s4_k6.txt"):
    if not line.startswith("FAMILLE"): continue
    vecs = [list(map(int, m.split(","))) for m in re.findall(r"\[([-\d,]+)\]", line)]
    key = ns['rref'](vecs)
    if key in seen: continue
    seen.add(key)
    if ns['analyse'](K6, vecs)[0] == "ADMISSIBLE": fams.append(vecs)
print("réseaux admissibles k=6 :", len(fams))
vecs = fams[0]
Km = sp.Matrix(vecs).T            # 12 x r
r = Km.shape[1]
rows = [list(Km.row(i)) for i in range(12)]
# base de Λ : HNF des lignes (en tant que vecteurs de Z^r)
H = hermite_normal_form(sp.Matrix(rows).T)   # colonnes = base de Λ
Bl = H[:, :H.rank()] if H.shape[1] > H.rank() else H
Bl = sp.Matrix(Bl)
rk = Bl.shape[1]
coords = [list(Bl.solve(sp.Matrix(row))) for row in rows]   # coordonnées entières dans la base de Λ
assert all(all(sp.Integer(c) == c for c in co) for co in coords)
X = sp.symbols(f"X0:{rk}")
def mono(co): return sp.Mul(*[X[i]**int(co[i]) for i in range(rk)])
PU = sum(mono(c) for c in coords[:6]); PV = sum(mono(c) for c in coords[6:])
# décalage pour obtenir de vrais polynômes
def shift(expr):
    P = sp.Poly(expr, *X) if False else None
    mins = [min(sp.degree(t, X[i]) if t.has(X[i]) else 0 for t in sp.Add.make_args(sp.expand(expr * sp.Mul(*[X[i]**50 for i in range(rk)])))) for i in range(rk)]
    return sp.expand(expr * sp.Mul(*[X[i]**(50 - 0) for i in range(rk)]))
PUp = sp.expand(PU * sp.Mul(*[x**60 for x in X])); PVp = sp.expand(PV * sp.Mul(*[x**60 for x in X]))
G = sp.gcd(PUp, PVp)
FU = sp.cancel(PUp / G); FP = sp.cancel(PVp / G)
print("rang Λ =", rk)
print("P_U =", PU); print("P_V =", PV)
print("G_U (pgcd, à monôme près) =", sp.factor(G)); print("F_U =", sp.factor(FU)); print("F′ =", sp.factor(FP))
json.dump({"coords": [[int(c) for c in co] for co in coords], "FU": str(FU), "G": str(G), "FP": str(FP), "rk": rk,
           "base_K": [[int(v) for v in row] for row in rows]}, open("univ_k6.json", "w"), indent=1)
