#!/usr/bin/env python3
"""Strates cyclotomiques de F1 [Calc numérique certifié par contrôle exact] : pour n <= NMAX, couples (u mod n, c mod n)
tels que Φ_n | S(x^u, x^c), c.-à-d. S(ζ^u, ζ^c) = 0 pour ζ = exp(2iπ/n) (critère valable car S(x^u,x^c) ∈ Q[x]).
Contrôle exact (sympy rem) sur un représentant de chaque solution trouvée. Seuls les (u,c) donnant une configuration
admissible à 7 points (pour au moins un représentant positif) sont retenus séparément."""
import cmath, sys, math
import sympy as sp
NMAX = int(sys.argv[1]); x = sp.symbols('x')
res = {}
for n in range(2, NMAX+1):
    z = cmath.exp(2j*cmath.pi/n); sols = []
    for u in range(n):
        y = z**u; den = 1 + y + y*y
        for c in range(n):
            w = z**c
            if abs((1+y)*(1+y*y) + w*den) < 1e-9: sols.append((u, c))
    if sols: res[n] = sols
for n, sols in res.items():
    # contrôle exact sur le plus petit représentant (u,c) avec u >= 1, c > 6u (configuration admissible générique)
    ok = []
    for u, c in sols:
        uu = u if u else n; cc = c
        while cc <= 6*uu: cc += n
        f = sp.Poly(sp.expand((1+x**uu)*(1+x**(2*uu)) + x**cc*(1+x**uu+x**(2*uu))), x)
        ok.append(sp.rem(f, sp.Poly(sp.cyclotomic_poly(n, x), x)).is_zero)
    print(f"n={n:3d} : {len(sols)} couples (u mod n, c mod n) ; contrôle exact {sum(ok)}/{len(ok)} ; exemples {sols[:8]}")
