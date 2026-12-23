#!/usr/bin/env python3
"""Mission 3.3 — mécanisme de I = I_{≤2}. Multiplicité effective d'une classe fautive : m_eff = |S_A \\ (S_A ∩ S_B)| où S_A, S_B sont
les multiensembles de signatures (formes linéaires sur T) des arêtes de longueur ℓ dans A et B (les formes identiques se simplifient
dans P_{ℓ,q}). Lemme N [D] : si m_eff ≤ 2, les valeurs restantes sont {x, y} (A) et {u, w} (B) avec x + y = u + w (équation d'ordre 1) ;
par Newton à deux variables, Δ_q := x^q + y^q − u^q − w^q vérifie Δ_q = s Δ_{q−1} − e Δ_{q−2} + (Δ_2/2)·p'_{q−2}
(s = x + y, e = xy, p'_j = u^j + w^j, Δ_0 = Δ_1 = 0), donc Δ_q ∈ (Δ_2) = (P_{ℓ,2}) pour tout q : la classe ne contribue que sa quadrique.
Ce script calcule m_eff pour toutes les classes fautives des 90 cas et vérifie l'identité de récurrence symboliquement (sympy)."""
import json, itertools
from collections import Counter
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp
ICI = Path(__file__).resolve().parent
exec((ICI / "radical.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
# vérification symbolique de la récurrence (indépendante des données)
x, y, u, w = sp.symbols("x y u w"); s = x + y
sub = {w: x + y - u}                                    # contrainte d'ordre 1
D = lambda q: sp.expand((x**q + y**q - u**q - w**q).subs(sub))
pp = lambda j: (u**j + w**j).subs(sub)
recurrence_ok = all(sp.expand(D(q) - (s*D(q-1) - x*y*D(q-2) + sp.Rational(1, 2)*D(2)*pp(q-2))) == 0 for q in range(3, 13))
print("récurrence de Newton vérifiée symboliquement pour q = 3..12 :", recurrence_ok)
res = []
for c in json.load(open(ICI / "cas_90.json")):
    A, B = c["A"], c["B"]; r0 = analyse(A, B); r = r0["dim_ker_Phi"]; k = len(A); L, P = phi(A, B); base = noyau(P, 2*k)
    G, eA, eB = generateurs(A, B, base, r); meff = {}
    for l in eA:
        CA, CB = Counter(eA[l]), Counter(eB[l])
        if CA == CB: continue
        meff[l] = sum((CA - CB).values())
    res.append(dict(cas=c["nom"], m_eff_classes_fautives={str(l): m for l, m in sorted(meff.items())}, m_eff_max=max(meff.values()),
                    m_classes_fautives={str(l): len(eA[l]) for l in sorted(meff)}))
bil = dict(cas=len(res), recurrence_Newton_ok=recurrence_ok, m_eff_max=dict(Counter(x["m_eff_max"] for x in res)),
           cas_expliques_par_lemme_N=sum(x["m_eff_max"] <= 2 for x in res))
print("BILAN", json.dumps(bil, ensure_ascii=False))
Path("resultats_mecanisme_quadratique.json").write_text(json.dumps(dict(bilan=bil, cas=res), ensure_ascii=False, indent=1))
