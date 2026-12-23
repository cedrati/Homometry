#!/usr/bin/env python3
"""Point 1 (resserrement du Lemme M) — murs définis par les SEULES équations |ℓ_p(t)| = |ℓ_q(t)| (p ≠ q), avec un
TÉMOIN D'INVERSION explicite pour chaque mur ; les annulations ℓ_p(t) = 0 ne servent que de contrôle redondant.
Témoin pour un mur t0 : une équation ℓ_p = s ℓ_q à solution unique t0, de valeur commune v = ℓ_p(t0) ≠ 0 ; alors
sign(|ℓ_p| - |ℓ_q|) est constant et opposé sur ]t0 - δ, t0[ et ]t0, t0 + δ[ (calcul exact en t0 ± δ, δ = 1/1000,
inférieur à la moitié de l'écart minimal entre murs, qui est 1/2) : inversion stricte de l'ordre de |ℓ_p| et |ℓ_q|.
Arithmétique exacte (Fractions) ; aucun flottant."""
import itertools
from fractions import Fraction as Fr
from collections import defaultdict
from pathlib import Path
LA = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]
F = [((LA[j][0]-LA[i][0]), (LA[j][1]-LA[i][1])) for i, j in itertools.combinations(range(7), 2)]
val = lambda f, t: f[0] + f[1]*t
sol = defaultdict(list); ident = imposs = 0
for p, q in itertools.combinations(range(21), 2):
    for s in (1, -1):
        a, b = F[p][0] - s*F[q][0], F[p][1] - s*F[q][1]
        if b == 0: ident += (a == 0); imposs += (a != 0); continue
        sol[Fr(-a, b)].append((p, q, s))
murs = sorted(sol)
ecart = min(b - a for a, b in zip(murs, murs[1:])); d = Fr(1, 1000)
assert d < ecart/2
out = [f"équations |ℓp|=|ℓq| : {2*210} ; identiques {ident} ; impossibles {imposs} ; à solution unique {sum(len(v) for v in sol.values())}",
       f"murs (équations par paires SEULES) : {len(murs)} ; écart minimal entre murs : {ecart} ; δ = {d}", ""]
sans_temoin = []
for t0 in murs:
    tem = None
    for p, q, s in sol[t0]:
        v = val(F[p], t0)
        if v == 0: continue
        g = lambda t: abs(val(F[p], t)) - abs(val(F[q], t))
        gm, gp = g(t0 - d), g(t0 + d)
        if gm * gp < 0: tem = (p, q, s, v, gm, gp); break
    if tem is None: sans_temoin.append(t0)
    else:
        p, q, s, v, gm, gp = tem
        out.append(f"  t0={str(t0):6s} témoin : |ℓ{p}| vs |ℓ{q}| (ℓ{p}=({F[p][0]})+({F[p][1]})t, ℓ{q}=({F[q][0]})+({F[q][1]})t), "
                   f"valeur commune {v} ; signe de |ℓp|-|ℓq| : {'+' if gm > 0 else '-'} avant, {'+' if gp > 0 else '-'} après")
out += ["", f"murs SANS témoin d'inversion : {len(sans_temoin)} {sans_temoin}"]
ann = sorted({Fr(-f[0], f[1]) for f in F if f[1] != 0})
out.append(f"contrôle redondant : solutions des annulations ℓp = 0 : {[str(x) for x in ann]} ; toutes parmi les murs : {set(ann) <= set(murs)}")
Path("sortie_murs_temoins.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
