#!/usr/bin/env python3
"""Stratification de F1 par les exceptions à (H) [D pour la liste, Calc pour les tests].
Factorisation universelle dans Z[y^±1, z^±1] : F_U = T(y) (support (0,0),(2,0),(3,0) ; coeffs 1,-1,1),
G_U = S(y,z) (support (0,0),(1,0),(2,0),(3,0),(0,1),(1,1),(2,1) ; coeffs 1). Réflexion étiquetée de F_U : s -> (3,0)-s.
Spécialisation pi_(u,c) : (i,j) -> i u + j c.
 (H1) injectivité de pi sur supp F_U et supp G_U ;
 (H2) pas de fusion de deux groupes universels distincts (valeurs distinctes dans Z^2) dans F_U·G_U ni dans F_U^#·G_U.
Toute violation est une égalité a u + b c = 0 avec (a,b) = différence de deux éléments distincts de Z^2 : une DROITE
par l'origine du plan (u,c), donc un rapport t = c/u = -a/b (b != 0) ; b = 0 impose u = 0 (exclu).
Les droites se coupent toutes en (0,0) : il n'y a pas de points d'intersection multiples hors de l'origine, mais un même
rapport t peut porter plusieurs violations simultanées ; on les compte."""
import itertools, json
from fractions import Fraction as Fr
from collections import defaultdict
TF = {(0,0): 1, (2,0): -1, (3,0): 1}
SG = {(0,0):1,(1,0):1,(2,0):1,(3,0):1,(0,1):1,(1,1):1,(2,1):1}
def groupes(refl):
    g = defaultdict(list)
    for s in TF:
        e = (3 - s[0], -s[1]) if refl else s
        for t in SG: g[(e[0]+t[0], e[1]+t[1])].append((s, t))
    return g
viol = defaultdict(list)
def ajoute(v1, v2, motif):
    a, b = v1[0]-v2[0], v1[1]-v2[1]
    if b == 0: return   # u = 0
    viol[Fr(-a, b)].append(motif)
for X, nom in ((TF, "supp F_U"), (SG, "supp G_U")):
    for p, q in itertools.combinations(X, 2): ajoute(p, q, f"H1 {nom} {p}~{q}")
for refl in (False, True):
    g = groupes(refl); vals = sorted(g)
    for p, q in itertools.combinations(vals, 2):
        cp = sum(TF[s]*SG[t] for s, t in g[p]); cq = sum(TF[s]*SG[t] for s, t in g[q])
        ajoute(p, q, f"H2 {'F#G' if refl else 'FG'} {p}[{cp}]~{q}[{cq}]")
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
# rapports spéciaux pour les distances (R', 35) — pour comparaison
KI = (1,1,2,3,3,4,5,5,6); KX = (-6,-5,-3,-2,-1,-1,0,0,1,2,4,5)
Rd = set()
for k in KX:
    for m in KI + (0,): Rd |= {Fr(m - k), Fr(-m - k)}
for k, k2 in itertools.combinations_with_replacement(KX, 2): Rd.add(Fr(-(k + k2), 2))
out = []
for t in sorted(viol):
    u, c = t.denominator, t.numerator
    A = [0, u, 3*u, 6*u, c, c+u, c+5*u]; B = [0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u]
    if len(set(A)) < 7 or len(set(B)) < 7: st = "collision de points (hors famille)"
    elif canon(A) == canon(B): st = "paire triviale"
    else: st = "ADMISSIBLE"
    out.append(dict(t=str(t), u=u, c=c, statut=st, special_distances=(t in Rd), nb_violations=len(viol[t]), motifs=viol[t]))
json.dump(out, open("exceptions_H.json", "w"), ensure_ascii=False, indent=1)
print(f"rapports violant (H) : {len(out)}")
for o in out:
    print(f"  t={o['t']:6s} {o['statut']:36s} spécial_distances={o['special_distances']!s:5s} violations={o['nb_violations']}")
adm = [o for o in out if o["statut"] == "ADMISSIBLE"]
print("admissibles :", [o["t"] for o in adm])
print("dont NON spéciaux pour les distances :", [o["t"] for o in adm if not o["special_distances"]])
