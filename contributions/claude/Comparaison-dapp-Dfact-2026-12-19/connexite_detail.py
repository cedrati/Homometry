#!/usr/bin/env python3
"""Étape 4 — détail des graphes bipartis de coïncidences pour TOUS les choix admissibles F = f·R des 109 fibres :
 G1 = arêtes (s,t) des groupes de coefficient 1 seulement (critère suffisant du Théorème 2(a)) ;
 G0 = arêtes de TOUS les groupes, y compris de coefficient nul (contraintes effectivement imposées par E(F,G)).
Pour un groupe de plusieurs couples, on relie les couples du groupe entre eux via leurs sommets (hyperarête)."""
import json, itertools
from collections import defaultdict, Counter
from pathlib import Path
exec(open(Path(__file__).resolve().parent / "dapp_independant.py").read().split("# ------------------------------------------------------------------ campagne")[0])
def composantes(F, G, tous):
    SF, SG = sorted(F.d), sorted(G.d); par = {}
    def find(a):
        while par.setdefault(a, a) != a: a = par[a]
        return a
    def union(a, b): par[find(a)] = find(b)
    for refl in (False, True):
        grp = defaultdict(list)
        for i, s in enumerate(SF):
            e = (SF[0] + SF[-1] - s) if refl else s
            for j, t in enumerate(SG): grp[e + t].append((i, j))
        for e, mem in grp.items():
            coef = sum(F.d[SF[i]] * G.d[SG[j]] for i, j in mem)
            if tous or coef == 1:
                for i, j in mem: union(("F", i), ("G", j))
            if tous and len(mem) > 1:      # les couples d'un même groupe ont même valeur : relie leurs sommets
                for (i, j), (k, l) in zip(mem, mem[1:]): union(("F", i), ("F", k))
    return len({find(("F", i)) for i in range(len(SF))} | {find(("G", j)) for j in range(len(SG))})
r = json.load(open("resultats_109.json")); stat = Counter(); lignes = []  # (variable de boucle : fb, pour ne pas masquer le symbole x)
for fb in r:
    A, B = fb["A"], fb["B"]; fib = fibre_factorisee(A, B); Pa = NT["Pol"]({a: 1 for a in A})
    for g, e, _, _ in fib["facteurs"]:
        Fp = NT["parse"](g)
        if NT["is_recip"](Fp): continue
        Gq = NT["divmod_exact"](Pa, Fp)
        if Gq is None: continue
        PB = Fp.rev() * Gq
        if not (all(v == 1 for v in PB.d.values()) and len(PB.d) == 7): continue
        c1, c0 = composantes(Fp, Gq, False), composantes(Fp, Gq, True)
        stat[(c1, c0)] += 1
        if c1 > 1: lignes.append(f"fibre {fb["indice0"]:3d} {fb["famille"]:22s} choix deg F={Fp.deg():2d} : composantes G1={c1}, G0={c0}")
out = [f"choix (f irréductible, R = 1) examinés : {sum(stat.values())} ; (composantes G1, composantes G0) : {dict(stat)}"] + lignes
Path("sortie_connexite_detail.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
