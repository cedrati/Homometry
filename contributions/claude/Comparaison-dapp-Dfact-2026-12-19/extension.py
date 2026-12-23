#!/usr/bin/env python3
"""Étape 5 — extension ciblée.
 (a) Contrôle croisé : les 109 fibres de la PR #34 (diamètres 26–45) = les paires de la liste z7b (PR #21) de même
     diamètre ? (deux énumérations indépendantes : C++ par signatures triées / C de la PR #21).
 (b) EXHAUSTIF sur la liste z7b : toutes les paires de diamètre 46–60 (132 paires) : d_app et D_fact.
 (c) SONDAGE (graine fixée) : 40 paires tirées dans les diamètres 61–112 : d_app et D_fact.
 (d) SONDAGE de configurations NON ambiguës (20 tirées, diamètres 26–45) : aucun choix factoriel admissible n'existe
     (D_fact non défini) ; on donne d_app des paires triviales (A, A) et (A, D-A) à titre de comparaison."""
import json, random, sys, math
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "dapp_independant.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
paires = []
for line in open(ICI / "deps" / "z7b_6_112.txt"):
    s = [sorted(map(int, t.split())) for t in line.strip().split(";") if t.strip()]
    paires.append((max(s[0]), s[0], s[1]))
# (a)
f34 = json.load(open(ICI / "fibres_ambigues_k7_D26_45.json"))["fibres"]
E34 = {frozenset([canon(f["representatives"][0]), canon(f["representatives"][1])]) for f in f34}
Ez = {frozenset([canon(a), canon(b)]) for D, a, b in paires if 26 <= D <= 45}
print(f"(a) PR #34 : {len(E34)} fibres ; z7b (26–45) : {len(Ez)} paires ; ensembles égaux : {E34 == Ez}")
def lance(sel, nom):
    fib = [{"representatives": [a, b]} for D, a, b in sel]
    res = campagne(fib, f"resultats_{nom}.json")
    from collections import Counter
    print(f"   {nom} : croisé (d_app, D_fact) = {dict(Counter((x['d_app'], x['D_fact']) for x in res))} ; "
          f"espaces égaux {sum(x['egalite_des_espaces'] for x in res)}/{len(res)} ; familles {dict(Counter(x['famille'].split(' ')[0] for x in res))}")
print("(b) exhaustif z7b, diamètres 46–60"); lance([p for p in paires if 46 <= p[0] <= 60], "z7b_46_60")
random.seed(20261219)
print("(c) sondage 40 paires, diamètres 61–112"); lance(random.sample([p for p in paires if 61 <= p[0] <= 112], 40), "sondage_61_112")
# (d)
print("(d) sondage de 20 configurations non ambiguës")
amb = {canon(f["representatives"][0]) for f in f34} | {canon(f["representatives"][1]) for f in f34}
out = []
while len(out) < 20:
    D = random.randint(26, 45); A = sorted([0, D] + random.sample(range(1, D), 5))
    if canon(A) in amb: continue
    fib = fibre_factorisee(A, A); o = NT["instance"]({**fib, "B_attendu": A}) if False else None
    # choix admissibles produisant un partenaire NON trivial : aucun (A non ambigu)
    Pa = NT["Pol"]({a: 1 for a in A}); nontriv = 0
    for g, e, _, _ in fib["facteurs"]:
        Fp = NT["parse"](g)
        if NT["is_recip"](Fp): continue
        Gq = NT["divmod_exact"](Pa, Fp)
        if Gq is None: continue
        PB = Fp.rev() * Gq
        if all(v == 1 for v in PB.d.values()) and len(PB.d) == 7:
            Bset = sorted(PB.d); nontriv += canon(Bset) != canon(A)
    da_id = d_app(A, A)[0]; da_ref = d_app(A, sorted(D - a for a in A))[0]
    out.append(dict(A=A, choix_non_triviaux=nontriv, d_app_A_A=da_id, d_app_A_reflet=da_ref))
    print(f"   A={A} choix factoriels non triviaux={nontriv} d_app(A,A)={da_id} d_app(A,D-A)={da_ref}")
Path("resultats_non_ambigus.json").write_text(json.dumps(out, indent=1))
