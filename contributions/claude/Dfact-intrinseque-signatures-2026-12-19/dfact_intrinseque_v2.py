#!/usr/bin/env python3
"""Verrouillage de la formule de D_fact (audit ChatGPT de la PR #38, §2) — calcul DIRECT de la définition intrinsèque
   d_fact(F,G) = rang( base(Im Θ) ∪ {1_A, 1_B} ) - 2
pour CHAQUE choix admissible F = f·R, avec enregistrement de dimIm, dimImPlusTranslations, un_plus (1_A+1_B ∈ Im Θ),
un_moins (1_A-1_B ∈ Im Θ), la valeur intrinsèque, la valeur du raccourci dim Im Θ - 1, et une assertion de concordance
lorsque le raccourci est applicable (un_plus XOR un_moins, à l'orientation de B près).
Corpus : les 109 fibres (PR #34 régénérées) + extension z7b diamètres 46–60 (132) + sondage 61–112 (40, graine 20261219).
Ne modifie ni deps/noyau_theta.py ni les résultats antérieurs (nouveau fichier de sortie)."""
import json, random
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "dapp_independant.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
def dfact_intrinseque(A, B):
    fib = fibre_factorisee(A, B); k = 7; B0 = sorted(B); lignes = []
    Pa = NT["Pol"]({a: 1 for a in A}); facs = [(NT["parse"](g), e) for g, e, _, _ in fib["facteurs"]]
    o = NT["instance"](fib)                      # pour la liste des choix (F,G) déjà validés par le moteur PR #27
    # on refait les choix pour disposer de Im Θ explicitement
    fa = []; Q = Pa
    for f, e in facs:
        while True:
            q = NT["divmod_exact"](Q, f)
            if q is None: break
            fa.append(f); Q = q
    nonrec = [f for f in fa if not NT["is_recip"](f)]; rec = [f for f in fa if NT["is_recip"](f)]
    one = [Fr(1)]*k + [Fr(0)]*k; oneB = [Fr(0)]*k + [Fr(1)]*k
    vus = set()
    for f in sorted(set(nonrec), key=lambda p: sorted(p.d.items())):
        for m in range(len(rec) + 1):
            for sub in itertools.combinations(range(len(rec)), m):
                F = f
                for i in sub: F = F * rec[i]
                G = NT["divmod_exact"](Pa, F)
                if G is None: continue
                PB = F.rev() * G
                if not (all(v == 1 for v in PB.d.values()) and len(PB.d) == k): continue
                cle = tuple(sorted(F.d.items()))
                if cle in vus: continue
                vus.add(cle)
                e = NT["etude"](F, G); img = e["img"]; pb = e["ptsB"]
                refl = [v - pb[0] for v in pb] != [b - B0[0] for b in B0]
                if refl: img = [row[:k] + [-v for v in reversed(row[k:])] for row in img]
                dimIm = NT["rank"](img, 2*k); dimImT = NT["rank"](img + [one, oneB], 2*k)
                up = NT["in_span"]([a + b for a, b in zip(one, oneB)], img, 2*k); um = NT["in_span"]([a - b for a, b in zip(one, oneB)], img, 2*k)
                intr = dimImT - 2; racc = dimIm - 1
                applicable = (up != um)
                if applicable: assert intr == racc, (A, cle)
                lignes.append(dict(degF=F.deg(), nb_rec_dans_F=m, B_reflechi=refl, dimIm=dimIm, dimImPlusTranslations=dimImT,
                                   un_plus=up, un_moins=um, d_fact_intrinseque=intr, d_fact_raccourci=racc, raccourci_applicable=applicable))
    return lignes
paires = []
f34 = json.load(open(ICI / "fibres_ambigues_k7_D26_45.json"))["fibres"]
for f in f34: paires.append(("PR34", sorted(f["representatives"][0]), sorted(f["representatives"][1])))
z = []
for line in open(ICI / "deps" / "z7b_6_112.txt"):
    s = [sorted(map(int, t.split())) for t in line.strip().split(";") if t.strip()]; z.append((max(s[0]), s[0], s[1]))
paires += [("z7b_46_60", a, b) for D, a, b in z if 46 <= D <= 60]
random.seed(20261219)
paires += [("sondage_61_112", a, b) for D, a, b in random.sample([p for p in z if 61 <= p[0] <= 112], 40)]
res = []; nbchoix = 0; nonapp = 0; ecarts = 0
for src, A, B in paires:
    L = dfact_intrinseque(A, B); nbchoix += len(L); nonapp += sum(not l["raccourci_applicable"] for l in L)
    ecarts += sum(l["raccourci_applicable"] and l["d_fact_intrinseque"] != l["d_fact_raccourci"] for l in L)
    res.append(dict(source=src, A=A, B=B, D_fact_intrinseque=max(l["d_fact_intrinseque"] for l in L), choix=L))
Path("resultats_dfact_intrinseque_v2.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
from collections import Counter
print(f"paires : {len(res)} ; choix admissibles : {nbchoix} ; raccourci NON applicable : {nonapp} ; écarts intrinsèque/raccourci : {ecarts}")
print("D_fact intrinsèque par source :", {s: dict(Counter(r['D_fact_intrinseque'] for r in res if r['source'] == s)) for s in ('PR34', 'z7b_46_60', 'sondage_61_112')})
print("(un_plus, un_moins) :", dict(Counter((l['un_plus'], l['un_moins']) for r in res for l in r['choix'])))
