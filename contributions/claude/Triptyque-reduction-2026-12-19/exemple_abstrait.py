#!/usr/bin/env python3
"""Exemple abstrait (hors homométrie) montrant que « défaut tangent nul » n'implique pas « réduit » [D] :
I = (x²y, xy²) ⊂ Q[x,y], homogène. Zéros : les deux axes (x = 0) ∪ (y = 0) ; J = rad I = (xy).
Défaut tangent = dim J_1 − dim I_1 = 0 − 0 = 0, mais xy ∈ J_2 \\ I_2 (I_2 = 0) : I non radical (point immergé à l'origine).
Vérifié ici par sympy (réduction de xy modulo une base de Gröbner de I, et (xy)² ∈ I)."""
import sympy as sp
x, y = sp.symbols("x y")
G = sp.groebner([x**2*y, x*y**2], x, y, order="grevlex")
r1 = G.reduce(x*y)[1]; r2 = G.reduce((x*y)**2)[1]
print("base de Gröbner :", list(G.exprs))
print("xy mod I =", r1, "(≠ 0 : xy ∉ I)") ; print("(xy)^2 mod I =", r2, "(= 0 : xy ∈ rad I)")
print("partie linéaire de I : aucune ; formes linéaires nulles sur les deux axes : aucune ⇒ défaut tangent nul")
assert r1 != 0 and r2 == 0
