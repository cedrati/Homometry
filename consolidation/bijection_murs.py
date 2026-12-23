#!/usr/bin/env python3
"""Mission 3.1 — les 35 valeurs critiques de F₁ (PR #42, f1_chambres.py) et les 35 murs du Lemme M′ (PR #33, murs_temoins.py),
construits INDÉPENDAMMENT ici (deux constructions distinctes, aucun import), puis bijection explicite avec témoins des deux côtés.
 (M) murs : solutions uniques des équations |ℓ_p(t)| = |ℓ_q(t)|, p < q, parmi les 21 différences de A(t) = {0,1,3,6,t,t+1,t+5} (PR #33).
 (C) valeurs critiques : solutions de α+βt = ±(α'+β't) pour toutes les paires de formes parmi les 42 différences de A(t) ET de
     B(t) = {0,3,5,6,t,t+4,t+5}, plus les collisions (zéros de chaque forme de A et de B) (PR #42).
Lemme explicatif [D, vérifié ici] : le multiensemble des formes de B, au signe près, est égal à celui des formes de A ; et les zéros
des formes (collisions) sont parmi les murs (PR #33). Donc (C) = (M)."""
import itertools, json
from fractions import Fraction as Fr
from collections import Counter, defaultdict
from pathlib import Path
PA = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]; PB = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
def diffs(P): return [((P[j][0]-P[i][0]), (P[j][1]-P[i][1])) for i, j in itertools.combinations(range(7), 2)]
FA, FB = diffs(PA), diffs(PB)
# (M)
murs = defaultdict(list)
for p, q in itertools.combinations(range(21), 2):
    for s in (1, -1):
        a, b = FA[p][0] - s*FA[q][0], FA[p][1] - s*FA[q][1]
        if b != 0: murs[Fr(-a, b)].append(("A", p, "A", q, s))
# (C)
crit = defaultdict(list); tout = [("A", i, f) for i, f in enumerate(FA)] + [("B", i, f) for i, f in enumerate(FB)]
for (e1, i1, f1), (e2, i2, f2) in itertools.combinations(tout, 2):
    for s in (1, -1):
        if f1[1] - s*f2[1] != 0: crit[Fr(s*f2[0] - f1[0], f1[1] - s*f2[1])].append((e1, i1, e2, i2, s))
for e, F in (("A", FA), ("B", FB)):
    for i, f in enumerate(F):
        if f[1] != 0: crit[Fr(-f[0], f[1])].append((e, i, "collision"))
canon = lambda f: f if (f[1], f[0]) > (0, 0) or (f[1] == 0 and f[0] > 0) else (-f[0], -f[1])
lemme_formes = Counter(map(canon, FA)) == Counter(map(canon, FB))
collisions = sorted({Fr(-f[0], f[1]) for f in FA + FB if f[1] != 0})
M, C = sorted(murs), sorted(crit)
bij = [dict(t=str(t), temoin_mur=murs[t][0], temoin_critique=crit[t][0], nb_equations_mur=len(murs[t]), nb_equations_critiques=len(crit[t]), collision=(t in collisions)) for t in M if t in crit]
res = dict(nb_murs=len(M), nb_valeurs_critiques=len(C), egalite_des_ensembles=(M == C), lemme_formes_B_egales_formes_A_au_signe_pres=lemme_formes,
           collisions=[str(t) for t in collisions], collisions_parmi_les_murs=set(collisions) <= set(M), bijection=bij,
           murs_sans_image=[str(t) for t in M if t not in crit], critiques_sans_antecedent=[str(t) for t in C if t not in murs])
print(json.dumps({k: v for k, v in res.items() if k != "bijection"}, ensure_ascii=False, indent=1))
for b in bij: print(f"  t = {b['t']:6s}  mur : {b['temoin_mur']}   critique : {b['temoin_critique']}   collision : {b['collision']}")
Path("resultats_bijection_murs.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
