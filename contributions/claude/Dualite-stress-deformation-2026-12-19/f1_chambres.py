#!/usr/bin/env python3
"""Preuve par épuisement des chambres pour toute la famille F₁ (u ≠ 0, t = c/u ∈ Q ; par dilatation [D] on se ramène à u = 1).
A(t) = {0,1,3,6,t,t+1,t+5}, B(t) = {0,3,5,6,t,t+4,t+5}.
Les matrices N_A, N_B, Φ et M_σ ne dépendent que du TYPE COMBINATOIRE : ordre des 7 points de A et de B, et partition
des 21 paires de chaque ensemble selon l'égalité des longueurs (y compris les égalités entre A et B). Les valeurs de t où ce
type change sont en nombre fini : collisions (points confondus) et égalités |p_i - p_j| = |q_k - q_l| non identiques.
Entre deux valeurs critiques consécutives le type est constant ; il suffit donc de calculer en un point de chaque
chambre ouverte et en chaque valeur critique admissible. En chaque point on prend un représentant entier (u, c) avec c/u = t
et on exécute le moteur exact de dualite.py (y compris D_fact par le moteur factoriel de la PR #27).
Exclusions : collisions (non admissibles) et paires triviales (B translaté ou réfléchi de A)."""
import json, itertools
from fractions import Fraction as Fr
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "dualite.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
PA = [(0, 0), (1, 0), (3, 0), (6, 0), (0, 1), (1, 1), (5, 1)]          # (α, β) : point = α + β t
PB = [(0, 0), (3, 0), (5, 0), (6, 0), (0, 1), (4, 1), (5, 1)]
def diffs(P): return [(a2 - a1, b2 - b1) for (a1, b1), (a2, b2) in itertools.combinations(P, 2)]
D = diffs(PA) + diffs(PB); crit = set(); coll = set()
for P in (PA, PB):
    for (a, b) in diffs(P):
        if b != 0: coll.add(Fr(-a, b))
for (a, b), (a2, b2) in itertools.combinations(D, 2):
    for s in (1, -1):                                   # α+βt = s(α'+β't)
        if b - s*b2 != 0: crit.add(Fr(s*a2 - a, b - s*b2))
crit |= coll; crit = sorted(crit)
echantillons = [("critique", t) for t in crit] + [("chambre", (x + y) / 2) for x, y in zip(crit, crit[1:])] + [("chambre", crit[0] - 1), ("chambre", crit[-1] + 1)]
def canonique(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
out = []; exclus = []
for nature, t in sorted(echantillons, key=lambda z: z[1]):
    u, c = t.denominator, t.numerator
    A = sorted({0, u, 3*u, 6*u, c, c + u, c + 5*u}); B = sorted({0, 3*u, 5*u, 6*u, c, c + 4*u, c + 5*u})
    if len(A) < 7 or len(B) < 7: exclus.append((str(t), "collision")); continue
    m = min(A); A = [a - m for a in A]; m = min(B); B = [b - m for b in B]
    if canonique(A) == canonique(B): exclus.append((str(t), "triviale")); continue
    r = etudier(A, B); D_fact = max(ch["d_fact"] for ch in r["choix"]) if r["choix"] else None
    r.update(t=str(t), nature=nature, D_fact=D_fact, formule=(D_fact == 12 - r["nb_longueurs"] + r["dim_W_commun"]),
             V_max_egal_ker_Phi=any(ch["codim_V_dans_ker_Phi"] == 0 for ch in r["choix"]),
             K_max_unique_egal_ker_Phi=(r["nb_sous_espaces_K_max_distincts"] == 1 and r["dim_K_max"] == r["dim_ker_Phi"]))
    del r["choix"]; out.append(r)
    print(nature, t, "|L|", r["nb_longueurs"], "c", r["dim_W_commun"], "kerΦ", r["dim_ker_Phi"], "Kmax", r["dim_K_max"], "K∩", r["dim_K_inter"], "D_fact", D_fact,
          "formule", r["formule"], "Kmax=kerΦ", r["K_max_unique_egal_ker_Phi"], "V=kerΦ", r["V_max_egal_ker_Phi"], flush=True)
Path("resultats_f1_chambres.json").write_text(json.dumps(dict(valeurs_critiques=[str(t) for t in crit], exclus=exclus, points=out), ensure_ascii=False, indent=1, default=str))
print("valeurs critiques :", len(crit), "; points calculés :", len(out), "; exclus :", exclus)
for k in ("maxwell_collapse", "formule", "K_max_unique_egal_ker_Phi", "V_max_egal_ker_Phi", "K_somme_egal_ker_Phi", "tout_K_sigma_dans_ker_Phi"):
    print(f"  {k:28s}: {sum(bool(o[k]) for o in out)} / {len(out)}")
