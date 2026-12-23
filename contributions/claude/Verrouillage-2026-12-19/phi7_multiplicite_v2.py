#!/usr/bin/env python3
"""Multiplicité de Φ7 dans S_v(x) = a(x^u) + x^c b(x^u) quand c ≡ 4u (mod 7).
(1) Identité exacte utilisée dans la preuve : pour y racine primitive 7e, ζ S_v'(ζ) = u y Φ7'(y) + (4u - c) a(y),
    et Φ7'(y) = 7 y^6/(y-1) ; on vérifie (a) y a'(y) + y^5 b'(y) - (y Φ7'(y) + 4 a(y)) ≡ 0 mod Φ7, (b) (y-1)Φ7' ≡ 7y^6 mod Φ7.
(2) Contrôle exact : rem(S_v', Φ7) ≠ 0 pour tous les (u,c) admissibles, pgcd 1, c ≡ 4u mod 7, u <= 60, |c| <= 600
    (ou c >= 0 décalé) ; et recherche explicite de Φ7^2 | S_v (aucun cas attendu)."""
# v2 (verrouillage) : chemins relatifs (dossier deps/), aucune dépendance à l'environnement de travail.
from pathlib import Path as _P
DEPS = _P(__file__).resolve().parent / 'deps'

import sympy as sp, math
y, x = sp.symbols('y x'); a = (1+y)*(1+y**2); b = 1+y+y**2; P7 = sp.cyclotomic_poly(7, y)
ida = sp.rem(sp.expand(y*sp.diff(a, y) + y**5*sp.diff(b, y) - (y*sp.diff(P7, y) + 4*a)), P7, y)
idb = sp.rem(sp.expand((y-1)*sp.diff(P7, y) - 7*y**6), P7, y)
print("(1a) reste =", ida, " ; (1b) reste =", idb)
P7x = sp.Poly(sp.cyclotomic_poly(7, x), x); n = 0; mult2 = []
for u in range(1, 61):
    for c in range(-600, 601):
        if math.gcd(u, abs(c)) != 1 or (c - 4*u) % 7: continue
        if (u, c) in ((2, 1), (1, 4), (1, -3)): continue          # rapports triviaux (S_v = Φ7 exactement)
        A = [0,u,3*u,6*u,c,c+u,c+5*u]
        if len(set(A)) < 7: continue
        sh = -min(0, c)
        S = sp.Poly(sp.expand((1+x**u)*(1+x**(2*u))*x**sh + x**(c+sh)*(1+x**u+x**(2*u))), x)
        assert sp.rem(S, P7x).is_zero
        n += 1
        if sp.rem(S.diff(x), P7x).is_zero: mult2.append((u, c))
print(f"(2) couples testés (c ≡ 4u mod 7) : {n} ; cas Φ7^2 | S_v : {len(mult2)} {mult2[:5]}")
