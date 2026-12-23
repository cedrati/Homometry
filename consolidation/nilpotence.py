#!/usr/bin/env python3
"""Partie B — épaisseur et nilpotence (cas non réduits, corpus bornés). Pour J_1 = formes linéaires nulles sur K_+ (dim = E_tangent) :
  rang_Sym2 = rang de Sym²(J_1) → S_2/I_2, c.-à-d. rang({g_i g_j} modulo I_2) (produits mixtes compris) ;
  J_1² ⊆ I_2 ⇔ rang_Sym2 = 0 ;
  exposants par générateur (base de J_1) : s(g) = min{s : g^s ∈ I} (moteur linéaire) ;
  exposant d'un élément générique (combinaison à coefficients 1, 2, 3, ...) ;
  indice du nilradical : min{s : (rad I)^s ⊆ I} — calculé par Singular (resultats_singular.json), comparé ici.
Distinction : exposant de chaque générateur ≤ exposant maximal sur J_1 ≤ indice du nilradical (le nilradical contient aussi les générateurs de degré ≥ 2 de J)."""
import json, itertools
from fractions import Fraction as Fr
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "radical.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
_S = json.load(open(ICI / "resultats_singular.json")); SG = {d["cas"]: d for d in _S["cas"]}; SG[_S["cas_long"]["cas"]] = _S["cas_long"]   # cas long : exécution séparée
res = []
for c in json.load(open(ICI / "cas_90.json")):
    A, B = c["A"], c["B"]; r0 = analyse(A, B, True); r = r0["dim_ker_Phi"]
    if r0["exces_non_reduit"] == 0: continue
    k = len(A); L, P = phi(A, B); base = noyau(P, 2*k); G, eA, eB = generateurs(A, B, base, r)
    Ds = [[tuple(Fr(x) for x in row) for row in D] for D in r0["branches_D"]]
    Ks = [noyau(D, r) if D else [tuple(Fr(int(i == j)) for j in range(r)) for i in range(r)] for D in Ds]
    Jc, nc = contraintes_J(Ks, r, 1); J1 = noyau(Jc, nc)
    g = [{(i,): v[i] for i in range(r) if v[i] != 0} for v in J1]
    I2rows, nc2 = espace_I([x for x in G if x["q"] == 2], r, 2); base_rg = rang(I2rows, nc2)
    prods = [vec(mult(a, b), r, 2) for a, b in itertools.combinations_with_replacement(g, 2)]
    rang_sym2 = rang(I2rows + prods, nc2) - base_rg
    cache = {}
    def expo(f):
        pw = {(): Fr(1)}
        for s in range(1, 7):
            pw = mult(pw, f)
            if appartient(pw, G, r, s, cache): return s
        return None
    exps = [expo(x) for x in g]
    gen = {}
    for idx, x in enumerate(g):
        for mo, cf in x.items(): gen[mo] = gen.get(mo, Fr(0)) + cf * (idx + 1)
    e_gen = expo({m: v for m, v in gen.items() if v != 0})
    d = SG[c["nom"]]
    res.append(dict(cas=c["nom"], type_PR43=r0["type"], dim_J1=len(g), dim_Sym2=len(prods), rang_Sym2_vers_S2_mod_I2=rang_sym2,
                    J1_carre_dans_I2=(rang_sym2 == 0), exposants_generateurs=exps, exposant_generique=e_gen, exposant_max_J1=max(exps + [e_gen]),
                    indice_nilradical_Singular=None if d.get("delai_depasse") else d["indice_nilradical"]))
    print(json.dumps(res[-1], ensure_ascii=False), flush=True)
from collections import Counter
bil = dict(cas=len(res), dim_J1=dict(Counter(x["dim_J1"] for x in res)), J1_carre_dans_I2=sum(x["J1_carre_dans_I2"] for x in res),
           rang_Sym2_pour_dimJ1_sup_1=[(x["cas"], x["dim_J1"], x["rang_Sym2_vers_S2_mod_I2"]) for x in res if x["dim_J1"] > 1],
           triplets_expgen_expmax_indice=dict(Counter(f"{max(x['exposants_generateurs'])},{x['exposant_max_J1']},{x['indice_nilradical_Singular']}" for x in res)))
print("BILAN", json.dumps(bil, ensure_ascii=False, indent=1))
Path("resultats_nilpotence.json").write_text(json.dumps(dict(bilan=bil, cas=res), ensure_ascii=False, indent=1))
