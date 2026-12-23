#!/usr/bin/env python3
"""Campagne : protocole autocorrélation appliqué à F1 générique, aux 22 rapports spéciaux et aux 5 sporadiques.
Sortie JSON complète (toutes factorisations conservées) + tableau résumé."""
import json, itertools
from fractions import Fraction as Fr
from autocorr_fibres import fibre, canon
F1 = lambda u, c: ([0, u, 3*u, 6*u, c, c+u, c+5*u], [0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u])
SPO = [([0,4,5,8,10,15,17],[0,2,4,7,11,12,17]),([0,1,7,9,11,12,15],[0,1,3,4,9,11,15]),([0,3,5,7,10,11,12],[0,2,4,5,7,11,12]),
       ([0,2,7,8,9,12,15],[0,5,6,8,12,13,15]),([0,3,4,6,11,15,16],[0,1,4,5,11,13,16])]
# rapports spéciaux (même construction que speciaux_F1.py / certif_isolement_F1.py)
KI = (1,1,2,3,3,4,5,5,6); KX = (-6,-5,-3,-2,-1,-1,0,0,1,2,4,5)
R = set()
for k in KX:
    for m in KI + (0,): R |= {Fr(m - k), Fr(-m - k)}
for k, k2 in itertools.combinations_with_replacement(KX, 2): R.add(Fr(-(k + k2), 2))
cas = []
for u, c in [(1,13),(1,20),(1,31),(2,29),(3,40),(5,77),(7,100)]: cas.append(("F1 générique", f"(u,c)=({u},{c})", *F1(u, c)))
for t in sorted(R):
    u, c = t.denominator, t.numerator; A, B = F1(u, c)
    if len(set(A)) < 7 or len(set(B)) < 7 or canon(A) == canon(B): continue
    cas.append(("F1 spécial", f"t={t}", A, B))
for i, (A, B) in enumerate(SPO): cas.append(("sporadique", f"S{i+1}", A, B))
res = []; lignes = []
for typ, nom, A, B in cas:
    m = min(A); A0 = [a - m for a in A]; m = min(B); B0 = [b - m for b in B]
    f = fibre(A0)
    attendu = sorted({canon(A0), canon(B0)})
    classes = [tuple(c) for c in f["classes"]]
    irr = all(ok for _, _, ok, _ in f["facteurs"])
    ok = classes == attendu
    degs = sorted(((int(sp_deg)), e) for sp_deg, e in [(len(s), e) for s, e, _, _ in []])
    f.update({"type": typ, "nom": nom, "B_attendu": B0, "fibre_egale_attendue": ok, "tous_irreductibles_certifies": irr})
    res.append(f)
    nrec = len(f["facteurs"]) - 2*f["nb_paires_non_reciproques"]
    lignes.append(f"{typ:13s} {nom:16s} D={f['D']:4d} facteurs={len(f['facteurs']):2d} (réciproques {nrec:2d}, paires non réc. {f['nb_paires_non_reciproques']} mult {f['multiplicites_paires']}) "
                  f"alloc={f['allocations']:3d} sol01={len(f['solutions_01']):2d} classes={len(classes)} attendu={'OUI' if ok else 'NON'} irr_cert={'OUI' if irr else 'NON'}")
json.dump(res, open("sortie_campagne.json", "w"), ensure_ascii=False, indent=1, default=str)
open("sortie_campagne_resume.txt", "w").write("\n".join(lignes) + "\n")
print("\n".join(lignes))
