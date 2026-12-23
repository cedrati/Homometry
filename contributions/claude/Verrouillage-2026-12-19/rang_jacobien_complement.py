#!/usr/bin/env python3
"""Complément au point 3 : le facteur de degré 22 du pgcd est-il commun à d'autres mineurs ? On calcule des mineurs
supplémentaires (autres lignes) et on réduit le pgcd. Puis, pour tout facteur résiduel, rang en ses racines réelles
(évaluation numérique haute précision, mpmath, 60 chiffres, valeurs singulières)."""
import itertools, sympy as sp, mpmath
from pathlib import Path
exec(open("rang_jacobien.py").read().split("random.seed(11)")[0].replace('Path("sortie_rang_jacobien.txt")', 'Path("/dev/null")'))
P22 = None
base = sp.Poly(sp.sympify(open("sortie_rang_jacobien.txt").read().split("pgcd des mineurs = ")[1].split("\n")[0]), t)
g = base; out = []
for rows, cols in (([1,2,3,4,5,6,7,8,9,10], [1,2,3,4,5,6,8,9,10,11]), ([0,1,2,3,4,5,6,7,8,11], [1,2,3,4,5,6,9,10,11,12]),
                   ([0,2,4,6,8,10,12,14,16,18], [0,2,3,5,6,8,9,11,12,13])):
    d = sp.Poly(sp.expand(M.extract(rows, cols).det(method="bareiss")), t)
    g = sp.gcd(g, d); out.append(f"mineur lignes {rows} colonnes {cols} : degré {d.degree()} ; pgcd courant : {sp.factor(g.as_expr())}")
res = [f for f, e in sp.factor_list(g.as_expr())[1] if sp.Poly(f, t).degree() > 1]
out.append(f"facteurs résiduels de degré > 1 : {len(res)}")
mpmath.mp.dps = 60
for f in res:
    for r in sp.Poly(f, t).nroots(n=50):
        if abs(sp.im(r)) > 1e-30: continue
        Mv = sp.matrix2numpy(M.subs(t, sp.re(r)).evalf(60), dtype=object)
        sv = mpmath.svd_r(mpmath.matrix(Mv.tolist()), compute_uv=False)
        out.append(f"   racine réelle t ≈ {sp.N(sp.re(r), 12)} : 11e valeur singulière ≈ {mpmath.nstr(sorted(sv, reverse=True)[9], 5)} (rang 10 si non nulle)")
Path("sortie_rang_jacobien_complement.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
