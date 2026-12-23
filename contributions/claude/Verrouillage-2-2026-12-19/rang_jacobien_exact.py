#!/usr/bin/env python3
"""Point 3 — certificat de régularité ENTIÈREMENT exact (aucun flottant, aucune bibliothèque numérique).
1. J(t) jacobienne 21x14 (positions étiquetées de F1, u = 1), coefficients dans Z[t].
2. Contrôle symbolique J·v = 0 pour les 4 directions du plan de F1  =>  rang J(t) <= 10 pour tout t.
3. Les HUIT mineurs 10x10 du certificat (5 du premier calcul, dont un identiquement nul, puis 3 complémentaires),
   calculés comme polynômes de Z[t] (Bareiss exact), leur pgcd et sa factorisation.
4. Rang EXACT (sympy, rationnels) aux racines rationnelles du pgcd ; si le pgcd avait un facteur irréductible de
   degré > 1, on le signalerait (aucun flottant : la conclusion ne dépend que du pgcd et des rangs exacts).
Conclusion : rang J(t) = 10 pour tout t ∈ C hors des racines du pgcd ; aux racines, rang exact affiché."""
import itertools, sympy as sp
from pathlib import Path
t = sp.symbols('t')
LA = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]; LB = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
A = [a + b*t for a, b in LA]; B = [a + b*t for a, b in LB]
rows = []
for k in range(1, 22):
    row = [sp.Integer(0)]*14
    for side, X in ((0, A), (1, B)):
        sg = 1 if side == 0 else -1
        for i, j in itertools.combinations(range(7), 2):
            g = sg*2*k*(X[j] - X[i])**(2*k-1); row[side*7 + j] += g; row[side*7 + i] -= g
    rows.append([sp.expand(e) for e in row])
M = sp.Matrix(rows)
dirs = [sp.Matrix([1]*7 + [0]*7), sp.Matrix([0]*7 + [1]*7), sp.Matrix([a for a, b in LA] + [a for a, b in LB]), sp.Matrix([b for a, b in LA] + [b for a, b in LB])]
out = [f"(2) J·v = 0 pour les 4 directions du plan de F1 : {all(sp.expand(e) == 0 for v in dirs for e in M*v)}"]
mineurs = [(list(range(10)), [1,2,3,4,5,6,8,9,10,11]), (list(range(10)), [0,1,2,3,4,7,8,9,10,11]),
           (list(range(10)), [1,2,3,4,5,6,9,10,11,12]), (list(range(10)), [0,2,3,5,6,8,9,11,12,13]),
           (list(range(10)), [1,3,4,5,6,8,9,10,12,13]), ([1,2,3,4,5,6,7,8,9,10], [1,2,3,4,5,6,8,9,10,11]),
           ([0,1,2,3,4,5,6,7,8,11], [1,2,3,4,5,6,9,10,11,12]), ([0,2,4,6,8,10,12,14,16,18], [0,2,3,5,6,8,9,11,12,13])]
g = sp.Poly(0, t)
for r, c in mineurs:
    d = sp.Poly(sp.expand(M.extract(r, c).det(method="bareiss")), t)
    g = sp.gcd(g, d) if not g.is_zero else d
    out.append(f"(3) mineur lignes {r} colonnes {c} : {'identiquement nul' if d.is_zero else 'degré ' + str(d.degree())}")
fl = sp.factor_list(g.as_expr())
out.append(f"(3) pgcd des 8 mineurs = {sp.factor(g.as_expr())}")
haut = [f for f, e in fl[1] if sp.Poly(f, t).degree() > 1]
out.append(f"    facteurs irréductibles de degré > 1 dans le pgcd : {len(haut)}")
racines = sorted({sp.Rational(-sp.Poly(f, t).all_coeffs()[1], sp.Poly(f, t).all_coeffs()[0]) for f, e in fl[1] if sp.Poly(f, t).degree() == 1})
for r0 in racines:
    out.append(f"(4) t = {r0} : rang exact de J = {M.subs(t, r0).rank()}")
Path("sortie_rang_jacobien_exact.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
