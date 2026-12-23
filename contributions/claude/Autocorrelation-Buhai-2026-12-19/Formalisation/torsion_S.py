#!/usr/bin/env python3
"""Certification exacte des points de torsion de S(x,y)=(1+x)(1+x^2)+y(1+x+x^2).

Utilise les sept courbes auxiliaires de Beukers--Smyth, §3.4.
Tous les calculs sont dans Q[x] : résultants, factorisations, polynômes cyclotomiques
et PGCD. Aucun test numérique de racines complexes.
"""
import sympy as sp

x, y = sp.symbols("x y")
S = (1 + x) * (1 + x**2) + y * (1 + x + x**2)

aux = [
    ("f1=S(x,-y)", S.subs(y, -y)),
    ("f2=S(-x,y)", S.subs(x, -x)),
    ("f3=S(-x,-y)", S.subs({x: -x, y: -y}, simultaneous=True)),
    ("f4=S(x^2,y^2)", S.subs({x: x**2, y: y**2}, simultaneous=True)),
    ("f5=S(x^2,-y^2)", S.subs({x: x**2, y: -y**2}, simultaneous=True)),
    ("f6=S(-x^2,y^2)", S.subs({x: -x**2, y: y**2}, simultaneous=True)),
    ("f7=S(-x^2,-y^2)", S.subs({x: -x**2, y: -y**2}, simultaneous=True)),
]

def phi(n):
    return int(sp.totient(n))

def cyclotomic_order(poly, degree_bound=6):
    """Renvoie n si poly=Phi_n, sinon None; comparaison exacte."""
    P = sp.Poly(poly, x, domain=sp.QQ).monic()
    for n in range(1, 2 * degree_bound**2 + 1):
        if phi(n) == P.degree() and sp.Poly(sp.cyclotomic_poly(n, x), x, domain=sp.QQ).monic() == P:
            return n
    return None

lines = []
candidate_orders = set()
lines.append("Résultants exacts Res_y(S, f_i) :")
for name, f in aux:
    R = sp.Poly(sp.resultant(S, f, y), x, domain=sp.QQ)
    coeff, factors = sp.factor_list(R.as_expr(), x)
    lines.append(f"{name}: {sp.factor(R.as_expr())}")
    for fac, exp in factors:
        F = sp.Poly(fac, x, domain=sp.QQ)
        if F.degree() == 0 or F.as_expr() == x:
            continue  # x=0 est hors du tore G_m
        n = cyclotomic_order(F)
        if n is not None:
            candidate_orders.add(n)
        else:
            # Une réduction irréductible de degré égal certifie l'irréductibilité sur Q.
            modular_witness = None
            for p in list(sp.primerange(2, 100)):
                fac_mod = sp.factor_list(F.as_expr(), modulus=p)[1]
                if (len(fac_mod) == 1
                    and sp.Poly(fac_mod[0][0], x, modulus=p).degree() == F.degree()
                    and fac_mod[0][1] == 1):
                    modular_witness = p
                    break
            if modular_witness is None:
                raise RuntimeError(f"Pas de certificat modulaire pour {F.as_expr()}")
            lines.append(f"  facteur non cyclotomique {F.as_expr()} : irréductible modulo {modular_witness}")

lines.append(f"Ordres possibles de x : {sorted(candidate_orders)}")
matches = []
for n in sorted(candidate_orders):
    phin = sp.Poly(sp.cyclotomic_poly(n, x), x, domain=sp.QQ)
    d = phi(n)
    # Si y est racine de l'unité d'ordre m et y appartient à Q(zeta_n),
    # phi(m) <= phi(n). Comme phi(m) >= sqrt(m/2), m <= 2*d^2.
    for m in range(1, 2*d*d + 1):
        if phi(m) > d:
            continue
        Rm = sp.Poly(sp.resultant(S, sp.cyclotomic_poly(m, y), y), x, domain=sp.QQ)
        g = sp.gcd(phin, Rm)
        if g.degree() > 0:
            matches.append((n, m, sp.factor(g.as_expr())))

lines.append(f"Couples d'ordres (ordre(x), ordre(y)) possibles : {matches}")
expected = [(7, 7, sp.cyclotomic_poly(7, x))]
if matches != expected:
    raise RuntimeError(f"Résultat inattendu : {matches}")

identity = sp.expand((1+x)*(1+x**2) + x**4*(1+x+x**2))
rem = sp.rem(identity, sp.cyclotomic_poly(7, x), x)
if rem != 0:
    raise RuntimeError(f"Identité y=x^4 non vérifiée : reste {rem}")

lines.append("Pour n=7, le PGCD est Phi_7(x), et y=x^4 est vérifié modulo Phi_7(x).")
lines.append("Conclusion exacte : les points de torsion sont (zeta_7^k, zeta_7^(4k)), k=1,...,6.")
print("\n".join(lines))
